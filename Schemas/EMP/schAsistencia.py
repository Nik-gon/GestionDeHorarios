from pydantic import BaseModel
from datetime import datetime
from Modelos.EMP.mdEnums import EstadoAsistenciaEnum

class AsistenciasBase(BaseModel):
    horariosId: int
    ticketId: int
    escaneoTimer: datetime
    estado: EstadoAsistenciaEnum

class AsistenciasCreate(AsistenciasBase):
    pass

class AsistenciasOut(AsistenciasBase):
    id: int

    class Config:
        from_attributes = True