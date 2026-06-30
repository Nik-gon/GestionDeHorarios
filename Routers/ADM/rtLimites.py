from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from Modelos.ADM.limites import Limites
from Modelos.ADM.usuarios import Usuario
from Schemas.ADM.schLimites import LimitesCreate, LimitesOut
from Utils.security import get_current_user # Guardia de seguridad

router = APIRouter(prefix="/limites", tags=["Límites Admin"])

# --- CONFIGURAR LÍMITES (POST) ---
@router.post("/", response_model=LimitesOut, status_code=status.HTTP_201_CREATED)
def configurar_limites(
    limite: LimitesCreate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    """
    Crea la configuración de límites para el usuario autenticado.
    Si ya existen, solicita usar PUT.
    """
    # 1. Seguridad: Siempre usamos el ID del token, ignoramos el del JSON si lo mandan
    usuario_id = current_user.id
    
    # 2. Verificar relación 1 a 1
    existente = db.query(Limites).filter(Limites.usuarioID == usuario_id).first()
    if existente:
        raise HTTPException(
            status_code=400, 
            detail="Ya tienes límites configurados. Usa PUT para actualizarlos."
        )
    
    # 3. Preparar datos forzando el usuarioID correcto
    datos_limite = limite.model_dump()
    datos_limite["usuarioID"] = usuario_id
    
    nuevo_limite = Limites(**datos_limite)
    db.add(nuevo_limite)
    db.commit()
    db.refresh(nuevo_limite)
    return nuevo_limite

# --- OBTENER MIS LÍMITES (GET) ---
@router.get("/mi-cuenta", response_model=LimitesOut)
def obtener_mis_limites(
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    """
    Retorna los límites del usuario que está haciendo la petición.
    """
    limites = db.query(Limites).filter(Limites.usuarioID == current_user.id).first()
    if not limites:
        raise HTTPException(status_code=404, detail="No has configurado tus límites aún")
    return limites

# --- ACTUALIZAR MIS LÍMITES (PUT) ---
@router.put("/mi-cuenta", response_model=LimitesOut)
def actualizar_mis_limites(
    nuevos_limites: LimitesCreate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    """
    Actualiza los límites del usuario autenticado.
    """
    limite = db.query(Limites).filter(Limites.usuarioID == current_user.id).first()
    if not limite:
        raise HTTPException(status_code=404, detail="No existen límites configurados para tu cuenta")

    # Actualización dinámica de campos
    for key, value in nuevos_limites.model_dump(exclude_unset=True).items():
        setattr(limite, key, value)

    db.commit()
    db.refresh(limite)
    return limite