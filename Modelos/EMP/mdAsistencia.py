from sqlalchemy import Column, Integer, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from database import Base
from mdEnums import EstadoAsistenciaEnum

class Asistencias(Base):
    __tablename__ = "asistencias"

    id = Column(Integer, primary_key=True, index=True)
    horariosId = Column(Integer, ForeignKey("horarios.id"))
    ticketId = Column(Integer, ForeignKey("tickets_empleado.id"))
    escaneoTimer = Column(DateTime)
    estado = Column(Enum(EstadoAsistenciaEnum))

   # Relaciones Directas
    horario = relationship("Horario", back_populates="asistencia")
    ticket = relationship("TicketsEmpleado", back_populates="asistencia")