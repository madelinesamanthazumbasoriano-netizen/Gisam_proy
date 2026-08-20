from __future__ import annotations
import os, sqlite3
from datetime import datetime, timedelta, timezone
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pwdlib import PasswordHash
import config

ENV = os.getenv('GISAM_ENV', 'development').lower()
SECRET = os.getenv('GISAM_JWT_SECRET', '')
if ENV == 'production' and (len(SECRET) < 32 or SECRET == 'DEV_ONLY_CHANGE_ME'):
    raise RuntimeError('GISAM_JWT_SECRET inseguro o ausente en producción')
ALGORITHM = 'HS256'
ACCESS_MINUTES = int(os.getenv('GISAM_ACCESS_MINUTES', '60'))
if not SECRET:
    SECRET = 'DEV_ONLY_CHANGE_ME'

password_hash = PasswordHash.recommended()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/auth/token')

def db():
    return sqlite3.connect(config.DB_PATH, timeout=10)

def init_auth():
    with db() as conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS usuarios (
            id TEXT PRIMARY KEY, username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL, activo INTEGER NOT NULL DEFAULT 1,
            creado_en TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)''')

def create_access_token(user_id: str, username: str):
    now = datetime.now(timezone.utc)
    payload = {'sub': user_id, 'username': username, 'iat': now, 'exp': now + timedelta(minutes=ACCESS_MINUTES)}
    return jwt.encode(payload, SECRET, algorithm=ALGORITHM)

def current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET, algorithms=[ALGORITHM])
        user_id = payload.get('sub')
        username = payload.get('username')
        if not user_id or not username:
            raise ValueError()
        return {'id': user_id, 'username': username}
    except Exception as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Token inválido o expirado') from exc

def authenticate(username: str, password: str):
    with db() as conn:
        row = conn.execute('SELECT id, username, password_hash, activo FROM usuarios WHERE username=?', (username,)).fetchone()
    if not row or not row[3] or not password_hash.verify(password, row[2]):
        return None
    return {'id': row[0], 'username': row[1]}

def register_user(username: str, password: str):
    if len(username) < 3 or len(password) < 8:
        raise HTTPException(status_code=400, detail='Usuario mínimo 3 caracteres y contraseña mínimo 8')
    import uuid
    user_id = str(uuid.uuid4())
    try:
        with db() as conn:
            conn.execute('INSERT INTO usuarios(id, username, password_hash) VALUES (?, ?, ?)',
                         (user_id, username.strip(), password_hash.hash(password)))
    except sqlite3.IntegrityError as exc:
        raise HTTPException(status_code=409, detail='Usuario ya existe') from exc
    return {'id': user_id, 'username': username.strip()}

async def login(form: OAuth2PasswordRequestForm):
    user = authenticate(form.username, form.password)
    if not user:
        raise HTTPException(status_code=401, detail='Credenciales incorrectas')
    return {'access_token': create_access_token(user['id'], user['username']), 'token_type': 'bearer'}
