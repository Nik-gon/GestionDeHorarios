from pydantic import BaseModel
from typing import Optional
from decimal import Decimal

class TiendaBase(BaseModel):
    codigo: str
    nombre: str
    calle: str
    numero: int
    detalles: Optional[str] = None
    jefe_id: int
    latitud: Decimal
    longitud: Decimal
    qrSecret: str
    GPSOK: bool = False

class TiendaCreate(TiendaBase):
    pass

class TiendaOut(TiendaBase):
    id: int

    class Config:
        from_attributes = True