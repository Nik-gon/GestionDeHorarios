from sqlalchemy import Column, Integer, String, Time
from sqlalchemy.orm import relationship
from database import Base

class TurnoMaestro(Base):
    __tablename__ = "turnos_maestros"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String)
    entrada = Column(Time)
    salida = Column(Time)
    jefe_id = Column(Integer)

    # Relaciones
    horarios = relationship("Horario", back_populates="turno")