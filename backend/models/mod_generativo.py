from __future__ import annotations

from pathlib import Path
from typing import Any

import config

MODEL_NAME = str(config.GENERATIVE_MODEL_PATH)


def cargar_desde_pretrained(
    clase: Any,
    nombre_modelo: str,
    **kwargs: Any,
) -> Any:
    """Carga un componente de Transformers evitando problemas de tipado estático."""
    return clase.from_pretrained(nombre_modelo, **kwargs)


def cargar_modelo_generativo() -> tuple[Any, Any]:
    """Carga el modelo generativo local sin descargar archivos."""

    modelo_path: Path = config.GENERATIVE_MODEL_PATH

    if not modelo_path.is_dir():
        raise FileNotFoundError(
            f"Modelo local no encontrado: {modelo_path}"
        )

    from transformers import AutoModelForCausalLM, AutoTokenizer
    import torch

    tokenizer = cargar_desde_pretrained(
        AutoTokenizer,
        MODEL_NAME,
        local_files_only=True,
    )

    modelo = cargar_desde_pretrained(
        AutoModelForCausalLM,
        MODEL_NAME,
        torch_dtype=torch.float16,
        device_map="auto",
        local_files_only=True,
    )

    return tokenizer, modelo


def construir_prompt(
    texto: str,
    emocion: str,
    contexto: list[dict[str, str]],
) -> str:
    """Construye el prompt contextual para el modelo generativo."""

    historial = ""

    for h in contexto:
        historial += f"Usuario: {h.get('texto', '')}\n"

    prompt = f"""
Eres un asistente de apoyo emocional empático y humano.

No diagnosticas trastornos mentales ni sustituyes a un psicólogo,
psiquiatra u otro profesional de la salud mental.

Estado emocional detectado: {emocion}

Conversación previa:
{historial}

Usuario: {texto}

Responde de forma natural, cálida y empática.

Primero intenta comprender cómo se siente el usuario y valida sus emociones.

Después, ofrece consejos prácticos y estrategias adecuadas para manejar
la situación y la emoción detectada.

Adapta la respuesta al contexto específico del usuario y evita repetir
frases genéricas.

Si la situación requiere apoyo profesional, recomienda buscar ayuda de
un psicólogo, terapeuta u otro profesional cualificado.

Si el usuario solicita ayuda profesional, utiliza la información de
ubicación disponible en el sistema para orientar la búsqueda de recursos
adecuados.

No inventes información sobre profesionales, instituciones o recursos.

Utiliza el contexto de conversaciones anteriores únicamente para mantener
la continuidad de la conversación.

No guardes información directamente en la base de datos. La aplicación
se encargará de gestionar la memoria y el almacenamiento de la conversación.

Da una respuesta útil, segura, humana y empática.
"""

    return prompt
