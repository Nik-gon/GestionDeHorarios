from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from Modelos.ADM.usuarios import Usuario
from Schemas.ADM.schUsuarios import UsuarioCreate, UsuarioOut
from Utils.security import get_password_hash, get_current_user # <--- Importamos el guardia

router = APIRouter(
    prefix="/usuarios",
    tags=["Usuarios Admin"]
)

# --- CREAR USUARIO (Registro) ---
# Se mantiene público para que nuevos clientes puedan registrarse
@router.post("/", response_model=UsuarioOut, status_code=status.HTTP_201_CREATED)
def crear_usuario(usuario: UsuarioCreate, db: Session = Depends(get_db)):
    existe = db.query(Usuario).filter(Usuario.email == usuario.email).first()
    if existe:
        raise HTTPException(status_code=400, detail="El email ya está registrado")
    
    datos_usuario = usuario.model_dump()
    datos_usuario["password"] = get_password_hash(datos_usuario["password"])
    
    nuevo_usuario = Usuario(**datos_usuario)
    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)
    return nuevo_usuario

# --- OBTENER MI PERFIL (MVP Way) ---
# En lugar de buscar por ID en la URL, el usuario pide sus propios datos
@router.get("/me", response_model=UsuarioOut)
def obtener_perfil_actual(current_user: Usuario = Depends(get_current_user)):
    """
    Retorna los datos del usuario dueño del Token actual.
    """
    return current_user

# --- ACTUALIZAR MI USUARIO ---
@router.put("/me", response_model=UsuarioOut)
def actualizar_mi_usuario(
    usuario_data: UsuarioCreate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    """
    Permite al usuario logueado actualizar sus propios datos.
    """
    # Si cambia la contraseña, hay que hashearla de nuevo
    update_data = usuario_data.model_dump(exclude_unset=True)
    if "password" in update_data:
        update_data["password"] = get_password_hash(update_data["password"])

    for key, value in update_data.items():
        setattr(current_user, key, value)
    
    db.commit()
    db.refresh(current_user)
    return current_user

# --- LISTAR TODOS (Solo para auditoría interna / Super Admin) ---
@router.get("/", response_model=List[UsuarioOut])
def listar_usuarios(
    db: Session = Depends(get_db), 
    current_user: Usuario = Depends(get_current_user) # Protegido
):
    # En un MVP real, aquí podrías verificar si current_user.es_admin es True
    return db.query(Usuario).all()

# --- ELIMINAR MI CUENTA ---
@router.delete("/me")
def eliminar_mi_usuario(
    db: Session = Depends(get_db), 
    current_user: Usuario = Depends(get_current_user)
):
    db.delete(current_user)
    db.commit()
    return {"message": "Tu cuenta ha sido eliminada correctamente"}