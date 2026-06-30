from pydantic import BaseModel, EmailStr
from typing import Optional
from .schEmpresas import EmpresaOut
from .schLimites import LimitesOut

class UsuarioBase(BaseModel):
    email: EmailStr
    tipoDoc: int
    numDoc: str
    telefono: Optional[str] = None

class UsuarioCreate(UsuarioBase):
    password: str
    planPagoOK: bool = False # Por defecto empieza en False

class UsuarioOut(UsuarioBase):
    id: int
    planPagoOK: bool

    class Config:
        from_attributes = True

class UsuarioDetalleOut(UsuarioOut):
    # Al agregar esto, FastAPI busca la relación en el modelo y la incluye
    empresas: list[EmpresaOut] = []
    limites: Optional[LimitesOut] = None
    
    class Config:
        from_attributes = True