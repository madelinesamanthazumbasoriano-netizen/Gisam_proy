# GISAM Etapa 2: checklist

## Ya integrado
- [x] Configuración por variables de entorno
- [x] Capa de autenticación preparada
- [x] Métricas básicas
- [x] Contrato de voz
- [x] Comunidad con moderación por defecto
- [x] Monedero/recompensas
- [x] Docker backend
- [x] .env.example
- [x] Pantallas de comunidad, música, juego, tienda y ajustes
- [x] API de estado
- [x] Arquitectura preparada para proveedores externos

## APIs que debes conseguir
1. Proveedor LLM, si vas a usar uno externo.
2. Spotify Developer, para música.
3. Servicio de autenticación/OAuth si no quieres gestionar cuentas tú mismo.
4. Opcional: proveedor de almacenamiento de audio.
5. Opcional: servicio de moderación de contenido.

## No metas todavía
- claves directamente en Flutter
- claves directamente en Git
- secretos dentro de `main.dart`
- datos clínicos reales en datasets de entrenamiento
- entrenamiento automático con conversaciones de usuarios

Las credenciales deben vivir en el backend o en un gestor de secretos.

## Para ejecutar esta etapa

Backend:
```bash
cd backend
python -m pip install -r requirements.txt
python api_produccion.py
```

Flutter:
```bash
cd mobile
flutter pub get
flutter run
```

Para teléfono físico:
```bash
flutter run --dart-define=GISAM_API_URL=http://IP_DEL_PC:8000
```

## Próxima etapa
- autenticación real
- PostgreSQL
- WebSocket
- voz STT/TTS real
- OAuth de Spotify
- moderación real
- sincronización cloud del progreso
- pruebas
- despliegue
