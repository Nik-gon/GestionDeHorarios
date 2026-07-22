from pydantic import BaseModel
from typing import Optional
from datetime import date, time
from Modelos.EMP.mdEnums import TipoHorarioEnum

class HorarioBase(BaseModel):
    empleadoId: int
    fecha: date
    trabajaOK: bool = True
    horaEntrada: Optional[time] = None
    horaSalida: Optional[time] = None
    turnoId: Optional[int] = None
    tipoHorario: TipoHorarioEnum

class HorarioCreate(HorarioBase):
    pass

class HorarioOut(HorarioBase):
    id: int

    class Config:
        from_attributes = True