from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from Modelos.ADM.empresas import Empresas
from Modelos.ADM.usuarios import Usuario
from Schemas.ADM.schEmpresas import EmpresaCreate, EmpresaOut
from Utils.security import get_current_user # Importamos la guardia del MVP

router = APIRouter(prefix="/empresas", tags=["Empresas Admin"])

# --- CREAR EMPRESA ---
@router.post("/", response_model=EmpresaOut, status_code=status.HTTP_201_CREATED)
def crear_empresa(
    empresa: EmpresaCreate, 
    db: Session = Depends(get_db), 
    current_user: Usuario = Depends(get_current_user)
):
    # Seguridad MVP: Forzamos que la empresa pertenezca al usuario del Token
    datos_empresa = empresa.model_dump()
    datos_empresa["usuarioID"] = current_user.id 
    
    nueva_empresa = Empresas(**datos_empresa)
    db.add(nueva_empresa)
    db.commit()
    db.refresh(nueva_empresa)
    return nueva_empresa

# --- LISTAR MIS EMPRESAS ---
@router.get("/", response_model=List[EmpresaOut])
def listar_empresas(
    db: Session = Depends(get_db), 
    current_user: Usuario = Depends(get_current_user)
):
    # Filtrado automático: un usuario NO puede ver empresas de otros
    return db.query(Empresas).filter(Empresas.usuarioID == current_user.id).all()

# --- ACTUALIZAR EMPRESA ---
@router.put("/{empresa_id}", response_model=EmpresaOut)
def actualizar_empresa(
    empresa_id: int, 
    empresa_data: EmpresaCreate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    # Buscamos la empresa asegurando que sea propiedad del usuario actual
    emp = db.query(Empresas).filter(
        Empresas.id == empresa_id, 
        Empresas.usuarioID == current_user.id
    ).first()
    
    if not emp:
        raise HTTPException(status_code=404, detail="Empresa no encontrada o no autorizada")

    # Actualizamos campos dinámicamente
    for key, value in empresa_data.model_dump(exclude_unset=True).items():
        setattr(emp, key, value)

    db.commit()
    db.refresh(emp)
    return emp

# --- ELIMINAR EMPRESA ---
@router.delete("/{id}")
def eliminar_empresa(
    id: int, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    # Seguridad: Solo el dueño puede borrar su empresa
    emp = db.query(Empresas).filter(
        Empresas.id == id, 
        Empresas.usuarioID == current_user.id
    ).first()
    
    if not emp:
        raise HTTPException(status_code=404, detail="Empresa no encontrada o no autorizada")
    
    db.delete(emp)
    db.commit()
    return {"message": "Empresa eliminada correctamente"}