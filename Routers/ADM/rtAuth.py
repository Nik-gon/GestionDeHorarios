from fastapi import APIRouter, Depends, HTTPException, status, Body
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta
from jose import jwt, JWTError

# Importamos utilidades, modelos y configuración
from database import get_db
from Utils.security import (
    verify_password, 
    create_access_token, 
    create_refresh_token, # Nueva función que agregamos a security
    SECRET_KEY, 
    ALGORITHM
)
from Modelos.ADM.usuarios import Usuario

router = APIRouter(
    prefix="/auth",
    tags=["Autenticación"]
)

# --- LOGIN ---
@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """
    Verifica credenciales y retorna un par de tokens (Access y Refresh).
    """
    # 1. Buscar usuario por email
    user = db.query(Usuario).filter(Usuario.email == form_data.username).first()
    
    # 2. Validar contraseña
    if not user or not verify_password(form_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales incorrectas",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 3. Generar Access Token (Corta duración para uso diario)
    access_token = create_access_token(data={"sub": user.email})
    
    # 4. Generar Refresh Token (Larga duración para mantener sesión)
    refresh_token = create_refresh_token(data={"sub": user.email})
    
    # 5. Retornar ambos siguiendo el estándar
    return {
        "access_token": access_token, 
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }

# --- REFRESH TOKEN ---
@router.post("/refresh")
def refresh_token_endpoint(refresh_token: str = Body(..., embed=True)):
    """
    Recibe un Refresh Token válido y genera un nuevo Access Token.
    Permite que el usuario no tenga que re-loguearse constantemente.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Token de refresco inválido o expirado",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # 1. Decodificar y validar que sea un token de tipo 'refresh'
        payload = jwt.decode(refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        token_type: str = payload.get("type")
        
        if email is None or token_type != "refresh":
            raise credentials_exception
            
    except JWTError:
        raise credentials_exception
    
    # 2. Si es válido, emitir un nuevo Access Token de 60 min
    new_access_token = create_access_token(data={"sub": email})
    
    return {
        "access_token": new_access_token, 
        "token_type": "bearer"
    }