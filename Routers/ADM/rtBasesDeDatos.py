import os
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from typing import List
from database import get_db
from Modelos.ADM.basesDeDatos import BasesDeDatos
from Modelos.ADM.empresas import Empresas # Necesario para validar propiedad
from Modelos.ADM.usuarios import Usuario
from Schemas.ADM.schBasesDeDatos import BasesDeDatosCreate, BasesDeDatosOut
from Utils.security import get_current_user

import os
from sqlalchemy import create_engine

router = APIRouter(prefix="/config-db", tags=["Configuración Bases de Datos"])

# Funcion para el manejo de multiples bases de datos
TENANTS_DIR = "./TenantsDB"
GENERIC_DB_NAME = "EMP.db"

@router.post("/", response_model=BasesDeDatosOut, status_code=status.HTTP_201_CREATED)
def registrar_base_datos(
    config: BasesDeDatosCreate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    """
    Registra la ruta y nombre de la base de datos para una empresa.
    Verifica que la empresa pertenezca al usuario autenticado y crea el archivo físico.
    """
    # 1. Validar que la empresaID enviada sea propiedad del usuario logueado
    empresa = db.query(Empresas).filter(
        Empresas.id == config.empresaID, 
        Empresas.usuarioID == current_user.id
    ).first()
    
    if not empresa:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="No tienes permiso para configurar esta empresa o la empresa no existe"
        )

    # 2. Evitar duplicados
    existe = db.query(BasesDeDatos).filter(BasesDeDatos.empresaID == config.empresaID).first()
    if existe:
        raise HTTPException(status_code=400, detail="Esta empresa ya tiene una base de datos configurada")

    nueva_db = BasesDeDatos(**config.model_dump())
    db.add(nueva_db)
    db.commit()
    db.refresh(nueva_db)

    # --- 3. CREACIÓN FÍSICA CONDICIONAL ---
    TENANTS_DIR = "./TenantsDB"
    os.makedirs(TENANTS_DIR, exist_ok=True)

    if current_user.planPagoOK:
        # Base dedicada para Premium
        nombre_archivo = f"{nueva_db.nombreBD}.db" if not nueva_db.nombreBD.endswith('.db') else nueva_db.nombreBD
        tenant_url = f"sqlite:///{TENANTS_DIR}/{nombre_archivo}"
        
        tenant_engine = create_engine(tenant_url)
        # Forzamos una conexión rápida para que SQLite cree el archivo vacío en el disco
        with tenant_engine.connect() as conn:
            pass 
    else:
        # Base genérica para Gratuitos
        generic_url = f"sqlite:///{TENANTS_DIR}/EMP.db"
        generic_engine = create_engine(generic_url)
        # Forzamos una conexión rápida
        with generic_engine.connect() as conn:
            pass

    return nueva_db

# --- REGISTRAR CONFIGURACIÓN DE DB ---
@router.post("/", response_model=BasesDeDatosOut, status_code=status.HTTP_201_CREATED)
def registrar_base_datos(
    config: BasesDeDatosCreate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    """
    Registra la ruta y nombre de la base de datos para una empresa.
    Verifica que la empresa pertenezca al usuario autenticado.
    """
    # 1. Validar que la empresaID enviada sea propiedad del usuario logueado
    empresa = db.query(Empresas).filter(
        Empresas.id == config.empresaID, 
        Empresas.usuarioID == current_user.id
    ).first()
    
    if not empresa:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="No tienes permiso para configurar esta empresa o la empresa no existe"
        )

    # 2. Evitar duplicados (Una base de datos por empresa para el MVP)
    existe = db.query(BasesDeDatos).filter(BasesDeDatos.empresaID == config.empresaID).first()
    if existe:
        raise HTTPException(status_code=400, detail="Esta empresa ya tiene una base de datos configurada")

    nueva_db = BasesDeDatos(**config.model_dump())
    db.add(nueva_db)
    db.commit()
    db.refresh(nueva_db)
    return nueva_db

# --- LISTAR DBS DE MIS EMPRESAS ---
@router.get("/", response_model=List[BasesDeDatosOut])
def listar_mis_dbs(
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    """
    Retorna todas las configuraciones de DB de todas las empresas del usuario.
    """
    return db.query(BasesDeDatos).join(Empresas).filter(Empresas.usuarioID == current_user.id).all()

# --- ACTUALIZAR CONFIGURACIÓN ---
@router.put("/{db_id}", response_model=BasesDeDatosOut)
def actualizar_config_db(
    db_id: int, 
    db_data: BasesDeDatosCreate, 
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user)
):
    # Buscamos la config asegurando el vínculo con el usuario a través de la tabla Empresas
    config = db.query(BasesDeDatos).join(Empresas).filter(
        BasesDeDatos.id == db_id,
        Empresas.usuarioID == current_user.id
    ).first()

    if not config:
        raise HTTPException(status_code=404, detail="Configuración no encontrada o no autorizada")

    for key, value in db_data.model_dump(exclude_unset=True).items():
        setattr(config, key, value)

    db.commit()
    db.refresh(config)
    return config


from Utils.dbManager import get_tenant_db # Ajustá la ruta según donde lo tengas

@router.get("/test-conexion/{empresa_id}")
def test_conexion_tenant(
    empresa_id: int, 
    db_empresa: Session = Depends(get_tenant_db)
):
    """
    Endpoint temporal para verificar a qué base de datos nos conectó el conserje.
    """
    # Obtenemos la URL del archivo al que está conectada la sesión actualmente
    db_url = str(db_empresa.get_bind().url)
    
    return {
        "status": "Éxito",
        "mensaje": f"El conserje te dio acceso a la empresa {empresa_id}",
        "archivo_conectado": db_url
    }