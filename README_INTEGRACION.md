# GISAM integrado: móvil + backend

## Flujo completo

```text
Flutter
   │
   ├── Inicio
   ├── Amigos / QR
   ├── Música
   ├── Comunidad
   ├── IA / Chat
   ├── Videojuego
   ├── Tienda
   └── Ajustes
   │
   ▼
FastAPI :8000
   │
   ▼
Pipeline GISAM
   ├── emoción textual
   ├── ML
   ├── DL
   ├── fusión
   ├── memoria
   ├── personalidad
   └── LLM local opcional
   │
   ├── SQLite
   ├── progreso / XP
   ├── misiones
   └── amistades
```

## 1. Backend00.

En `backend/`:

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

python -m pip install -r requirements.txt
python api.py
```

Comprueba:

```text
http://127.0.0.1:8000/health
```

## 2. Flutter

En `mobile/`:

```bash
flutter pub get
flutter run
```

### Android Emulator

La app usa por defecto:

```text
http://10.0.2.2:8000
```

### Teléfono físico

Ejecuta FastAPI en el PC y arranca Flutter con:

```bash
flutter run --dart-define=GISAM_API_URL=http://IP_DEL_PC:8000
```

Ejemplo:

```bash
flutter run --dart-define=GISAM_API_URL=http://192.168.1.20:8000
```

El teléfono y el PC deben estar en la misma red.

## 3. LLM

Pon un modelo compatible localmente en:

```text
backend/models/generative/
```

El backend lo detectará.

Si no hay modelo:

```text
ML + DL + reglas seguras
```

siguen funcionando.

Si hay modelo:

```text
ML + DL + contexto + LLM local
```

El LLM no recibe permiso para sobrescribir las respuestas de crisis.

## 4. Aprendizaje

El aprendizaje autónomo existente continúa separado:

- libros/conocimiento aprobado
- dataset local validado
- ML
- DL
- feedback explícito

La conversación móvil se guarda como memoria conversacional, pero no se convierte automáticamente en entrenamiento clínico.

## 5. Estado actual

Ya están integrados en esta etapa:

- API móvil
- chat real
- ML
- DL
- LLM opcional
- memoria
- personalidad
- feedback
- progreso
- XP
- misiones
- árbol
- QR de amigos
- lista de amigos
- navegación móvil
- fallback cuando el LLM no existe

## 6. Próxima capa

Después de validar esta integración, conviene añadir:

1. autenticación real
2. PostgreSQL para producción
3. WebSocket para chat en tiempo real
4. voz bidireccional
5. Spotify OAuth
6. comunidad con moderación
7. sincronización del árbol
8. cifrado y controles de privacidad
9. pruebas automatizadas
10. despliegue del backend
