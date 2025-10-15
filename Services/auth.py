# Clase RegisterUser para el registro de usuarios
class RegisterUser(BaseModel):
    email: EmailStr
    password: str
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
from passlib.context import CryptContext
from typing import Dict
from jose import jwt
from datetime import datetime, timedelta

router = APIRouter()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Base de datos simulada en memoria
users_db: Dict[str, Dict[str, str]] = {}
refresh_tokens_db: Dict[str, str] = {}

SECRET_KEY = "cambia_esta_clave_secreta"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 7 días

class LogoutRequest(BaseModel):
    refresh_token: str

@router.post("/logout")
def logout(request: LogoutRequest):
    # Buscar el email asociado al refresh token
    email = None
    for k, v in refresh_tokens_db.items():
        if v == request.refresh_token:
            email = k
            break
    if not email:
        raise HTTPException(status_code=401, detail="Refresh token inválido")
    # Eliminar el refresh token de la base en memoria
    del refresh_tokens_db[email]
    return {"msg": "Sesión cerrada correctamente"}
    email: EmailStr
    password: str

class LoginUser(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str
    refresh_token: str = None

class TokenRefreshRequest(BaseModel):
    refresh_token: str

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def create_refresh_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=REFRESH_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

@router.post("/register")
def register(user: RegisterUser):
    if user.email in users_db:
        raise HTTPException(status_code=400, detail="El email ya está registrado")
    hashed_password = pwd_context.hash(user.password)
    users_db[user.email] = {"email": user.email, "hashed_password": hashed_password}
    return {"msg": "Usuario registrado exitosamente"}

@router.post("/login", response_model=Token)
def login(user: LoginUser):
    db_user = users_db.get(user.email)
    if not db_user or not verify_password(user.password, db_user["hashed_password"]):
        raise HTTPException(status_code=401, detail="Credenciales inválidas")
    access_token = create_access_token(data={"sub": user.email})
    refresh_token = create_refresh_token(data={"sub": user.email})
    refresh_tokens_db[user.email] = refresh_token
    return {"access_token": access_token, "token_type": "bearer", "refresh_token": refresh_token}

@router.post("/refresh", response_model=Token)
def refresh_token(request: TokenRefreshRequest):
    # Buscar el email asociado al refresh token
    email = None
    for k, v in refresh_tokens_db.items():
        if v == request.refresh_token:
            email = k
            break
    if not email:
        raise HTTPException(status_code=401, detail="Refresh token inválido")
    try:
        payload = jwt.decode(request.refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
        email_from_token = payload.get("sub")
        if email_from_token != email:
            raise HTTPException(status_code=401, detail="Refresh token inválido")
    except Exception:
        raise HTTPException(status_code=401, detail="Refresh token inválido o expirado")
    access_token = create_access_token(data={"sub": email})
    return {"access_token": access_token, "token_type": "bearer"}
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

## Las definiciones de RegisterUser, LoginUser, Token y TokenRefreshRequest ya están antes de los endpoints
