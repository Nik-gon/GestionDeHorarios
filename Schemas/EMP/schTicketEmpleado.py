from pydantic import BaseModel
from typing import Optional
from datetime import date, time
from decimal import Decimal

class TicketsEmpleadoBase(BaseModel):
    empleadoId: int
    fecha: date
    horaEntrada: Optional[time] = None
    horaSalida: Optional[time] = None
    horasTrabajadas: Optional[Decimal] = None

class TicketsEmpleadoCreate(TicketsEmpleadoBase):
    pass

class TicketsEmpleadoOut(TicketsEmpleadoBase):
    id: int

    class Config:
        from_attributes = True