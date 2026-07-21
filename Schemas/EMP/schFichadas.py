from pydantic import BaseModel
from datetime import datetime
from decimal import Decimal
from Modelos.EMP.mdEnums import TipoFichadaEnum

class FichadasBase(BaseModel):
    empleadoId: int
    tiendaId: int
    escaneoTimer: datetime
    tipo: TipoFichadaEnum
    latitudEscaneo: Decimal
    longitudEescaneo: Decimal # Respetamos el nombre exacto de tu base de datos

class FichadasCreate(FichadasBase):
    pass

class FichadasOut(FichadasBase):
    id: int

    class Config:
        from_attributes = True