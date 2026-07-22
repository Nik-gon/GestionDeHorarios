from pydantic import BaseModel
from typing import Optional

class EmpleadoBase(BaseModel):
    legajo: str
    nombre: str
    numDoc: str
    telefono: Optional[str] = None
    tiendaId: int
    puesto_id: int
    fullTimeOK: bool = True
    activoOK: bool = True

class EmpleadoCreate(EmpleadoBase):
    pass

class EmpleadoOut(EmpleadoBase):
    id: int

    class Config:
        from_attributes = True