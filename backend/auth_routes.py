from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from fastapi.security import OAuth2PasswordRequestForm
from auth_jwt import init_auth, register_user, login, current_user

router = APIRouter(prefix='/auth', tags=['auth'])

class RegisterRequest(BaseModel):
    username: str = Field(min_length=3, max_length=64)
    password: str = Field(min_length=8, max_length=128)

@router.post('/register')
def register(req: RegisterRequest):
    return register_user(req.username, req.password)

@router.post('/token')
async def token(form: OAuth2PasswordRequestForm = Depends()):
    return await login(form)

@router.get('/me')
def me(user=Depends(current_user)):
    return user
