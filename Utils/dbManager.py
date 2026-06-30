import os
from fastapi import Depends, HTTPException, Path
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from database import get_db 
from Utils.security import get_current_user
from Modelos.ADM.basesDeDatos import BasesDeDatos

TENANTS_DIR = "./TenantsDB"
GENERIC_DB_NAME = "EMP.db"

def get_tenant_db(
    empresa_id: int = Path(..., description="ID de la empresa en la ruta"),
    current_user = Depends(get_current_user),
    admin_db: Session = Depends(get_db)
):
    # --- LÓGICA DE DERIVACIÓN ---
    
    # Caso A: Usuario con Plan de Pago (Base de datos dedicada)
    if current_user.planPagoOK:
        db_info = admin_db.query(BasesDeDatos).filter(
            BasesDeDatos.empresaID == empresa_id,
            BasesDeDatos.usuarioID == current_user.id
        ).first()

        if not db_info:
            raise HTTPException(status_code=403, detail="Base de datos dedicada no configurada.")
        
        nombre_archivo = f"{db_info.nombreBD}.db" if not db_info.nombreBD.endswith('.db') else db_info.nombreBD
        tenant_url = f"sqlite:///{TENANTS_DIR}/{nombre_archivo}"
    
    # Caso B: Usuario sin Plan de Pago (Base de datos genérica)
    else:
        # Aquí todos van a la misma base genérica
        tenant_url = f"sqlite:///{TENANTS_DIR}/{GENERIC_DB_NAME}"

    # --- CONEXIÓN ---
    tenant_engine = create_engine(tenant_url, connect_args={"check_same_thread": False})
    TenantSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=tenant_engine)

    db = TenantSessionLocal()
    try:
        yield db
    finally:
        db.close()