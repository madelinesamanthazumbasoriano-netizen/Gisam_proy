from __future__ import annotations
from fastapi import Depends
from fastapi.responses import JSONResponse
from api import app, inicializar_api_db
from auth import require_api_access
from auth_jwt import init_auth, current_user
from auth_routes import router as auth_router
from observability import mark_request, metrics
from voice_api import router as voice_router
from voice_api_v2 import router as voice_v2_router
from community_api import router as community_router, init_community
from gamification_api import router as game_router, init_gamification
from services.user_routes import router as user_router, init_state_db
from services.qr_routes import router as qr_router
from websocket_chat import router as websocket_router
from database import backend_database_mode
from google_auth import router as google_router, init_google_auth
from security.hardening import SecurityHeadersMiddleware, validate_security_config

app.include_router(auth_router)
app.include_router(google_router)
app.include_router(websocket_router)
app.include_router(voice_router, dependencies=[Depends(require_api_access)])
app.include_router(voice_v2_router, dependencies=[Depends(require_api_access)])
app.include_router(community_router, dependencies=[Depends(require_api_access)])
app.include_router(game_router, dependencies=[Depends(require_api_access)])
app.include_router(user_router, dependencies=[Depends(require_api_access)])
app.include_router(qr_router, dependencies=[Depends(require_api_access)])
app.add_middleware(SecurityHeadersMiddleware)

@app.on_event('startup')
def startup_extensions():
    validate_security_config(); inicializar_api_db(); init_auth(); init_google_auth(); init_community(); init_gamification()
    init_state_db()

@app.middleware('http')
async def observe(request, call_next):
    mark_request(request.url.path)
    return await call_next(request)

@app.get('/metrics', tags=['system'])
def get_metrics(): return JSONResponse(metrics())

@app.get('/system/status', tags=['system'])
def system_status():
    return {'api':'ok','database':backend_database_mode(),'modules':{
        'chat':True,'memory':True,'ml':True,'dl':True,'llm_adapter':True,
        'voice_adapter':True,'community':True,'gamification':True,
        'friends_qr':True,'jwt_auth':True,'websocket':True}}

@app.get('/users/me', tags=['auth'])
def users_me(user=Depends(current_user)):
    return user
