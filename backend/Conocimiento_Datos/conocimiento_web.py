"""Sincronización trazable de fuentes web de psicología autorizadas.

La sincronización recopila material educativo; no modifica modelos ni respuestas
clínicas por sí sola. Una fuente debe aprobarse explícitamente para poder usarse.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
import hashlib
import sqlite3
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from collections.abc import Sequence
import config
from core.modos import modo_activo


class ExtractorTexto(HTMLParser):
    _etiquetas = {"p", "li", "h1", "h2", "h3"}

    def __init__(self) -> None:
        super().__init__()
        self._activo = False
        self.partes: list[str] = []

    def handle_starttag(
    self,
    tag: str,
    attrs: Sequence[tuple[str, str | None]],
) -> None:
        if tag == "meta":
            atributos = dict(attrs)

            if (
                atributos.get("name") == "description"
                or atributos.get("property") == "og:description"
            ):
                contenido_meta = atributos.get("content") or ""
                descripcion = " ".join(
                contenido_meta.split()
            )

                if descripcion:
                    self.partes.append(descripcion)

        self._activo = tag in self._etiquetas


def _conexion() -> sqlite3.Connection:
    db = sqlite3.connect(config.DB_PATH, timeout=10)
    db.execute("PRAGMA busy_timeout = 10000")
    return db


def inicializar() -> None:
    with _conexion() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS conocimiento_web (
                url TEXT PRIMARY KEY,
                fuente TEXT NOT NULL,
                contenido TEXT NOT NULL,
                contenido_hash TEXT NOT NULL,
                obtenido_en TEXT NOT NULL,
                estado TEXT NOT NULL DEFAULT 'pendiente'
            )
        """)


def _dominio_permitido(url: str) -> bool:
    dominios = {urlparse(origen).netloc for _, origen in config.WEB_SOURCES}
    destino = urlparse(url)
    return destino.scheme == "https" and destino.netloc in dominios


def _requiere_actualizacion(url: str) -> bool:
    inicializar()
    with _conexion() as db:
        fila = db.execute("SELECT obtenido_en FROM conocimiento_web WHERE url = ?", (url,)).fetchone()
    if fila is None:
        return True
    try:
        ultima = datetime.fromisoformat(fila[0])
        return datetime.now(timezone.utc) - ultima >= timedelta(days=config.WEB_REFRESH_DAYS)
    except ValueError:
        return True


def sincronizar_fuente(nombre: str, url: str) -> str:
    """Actualiza una fuente configurada y deja cambios nuevos en estado pendiente."""
    if not _dominio_permitido(url):
        raise ValueError("La URL no pertenece a una fuente permitida")
    if not _requiere_actualizacion(url):
        return "sin_cambios"

    solicitud = Request(url, headers={"User-Agent": "GISAM-educacion/1.0"})
    with urlopen(solicitud, timeout=12) as respuesta:
        if not _dominio_permitido(respuesta.geturl()):
            raise ValueError("La redirección salió de un dominio permitido")
        codificacion = respuesta.headers.get_content_charset() or "utf-8"
        html = respuesta.read(1_500_000).decode(codificacion, errors="replace")

    extractor = ExtractorTexto()
    extractor.feed(html)
    contenido = "\n".join(extractor.partes)[:60_000]
    # Las definiciones de diccionario (por ejemplo, APA) pueden ser breves.
    if len(contenido) < 80:
        raise ValueError("La fuente no entregó texto suficiente")

    huella = hashlib.sha256(contenido.encode("utf-8")).hexdigest()
    ahora = datetime.now(timezone.utc).isoformat()
    inicializar()
    with _conexion() as db:
        previo = db.execute("SELECT contenido_hash, estado FROM conocimiento_web WHERE url = ?", (url,)).fetchone()
        estado = previo[1] if previo and previo[0] == huella else "pendiente"
        db.execute("""
            INSERT INTO conocimiento_web (url, fuente, contenido, contenido_hash, obtenido_en, estado)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(url) DO UPDATE SET
                fuente=excluded.fuente,
                contenido=excluded.contenido,
                contenido_hash=excluded.contenido_hash,
                obtenido_en=excluded.obtenido_en,
                estado=excluded.estado
        """, (url, nombre, contenido, huella, ahora, estado))

        # Las fuentes están en una lista de permitidos administrada por GISAM.
        # Su aprobación automática solo habilita el índice educativo; no convierte
        # el contenido web en etiquetas de respuesta, diagnóstico o crisis.
        if config.WEB_AUTO_APPROVE_ALLOWLIST:
            db.execute(
                "UPDATE conocimiento_web SET estado='aprobado' WHERE url = ?",
                (url,),
            )
    return "actualizada"


def actualizar_fuentes() -> dict[str, str]:
    """Sincroniza semanalmente si hay red; falla de forma silenciosa y local."""
    if not config.WEB_LEARNING_ENABLED or modo_activo() != "online":
        return {}
    resultados: dict[str, str] = {}
    for nombre, url in config.WEB_SOURCES:
        try:
            resultados[nombre] = sincronizar_fuente(nombre, url)
        except Exception as error:
            resultados[nombre] = f"error: {type(error).__name__}"
    return resultados


def aprobar_fuentes_de_lista_permitida() -> int:
    """Aprueba automáticamente las URLs declaradas por GISAM."""
    if not config.WEB_AUTO_APPROVE_ALLOWLIST:
        return 0
    inicializar()
    permitidas = [url for _, url in config.WEB_SOURCES]
    if not permitidas:
        return 0
    with _conexion() as db:
        actualizado = 0
        for url in permitidas:
            actualizado += db.execute(
                "UPDATE conocimiento_web SET estado='aprobado' WHERE url = ?",
                (url,),
            ).rowcount
    return actualizado


def aprobar_fuente(url: str) -> bool:
    """Marca una fuente revisada como disponible para recuperación futura."""
    inicializar()
    with _conexion() as db:
        actualizado = db.execute(
            "UPDATE conocimiento_web SET estado='aprobado' WHERE url = ?", (url,)
        ).rowcount
    return actualizado == 1


def buscar_conocimiento(consulta: str, limite: int = 3) -> list[dict[str, str]]:
    """Recupera solo extractos aprobados, con su fuente y URL de origen."""
    inicializar()
    terminos = [t for t in consulta.casefold().split() if len(t) >= 4]
    if not terminos:
        return []
    with _conexion() as db:
        filas = db.execute(
            "SELECT fuente, url, contenido FROM conocimiento_web WHERE estado='aprobado'"
        ).fetchall()
    resultados: list[tuple[int, dict[str, str]]] = []
    for fuente, url, contenido in filas:
        puntaje = sum(contenido.casefold().count(termino) for termino in terminos)
        if puntaje:
            resultados.append((puntaje, {"fuente": fuente, "url": url, "extracto": contenido[:700]}))
    return [resultado for _, resultado in sorted(resultados, reverse=True, key=lambda item: item[0])[:limite]]
