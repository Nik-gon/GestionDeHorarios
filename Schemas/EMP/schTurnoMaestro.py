from pydantic import BaseModel
from datetime import time

class TurnoMaestroBase(BaseModel):
    nombre: str
    entrada: time
    salida: time
    jefe_id: int

class TurnoMaestroCreate(TurnoMaestroBase):
    pass

class TurnoMaestroOut(TurnoMaestroBase):
    id: int

    class Config:
        from_attributes = True