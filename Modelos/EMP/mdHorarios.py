from sqlalchemy import Column, Integer, Boolean, Date, Time, ForeignKey, Enum
from sqlalchemy.orm import relationship
from database import Base
from mdEnums import TipoHorarioEnum

class Horario(Base):
    __tablename__ = "horarios"

    id = Column(Integer, primary_key=True, index=True)
    empleadoId = Column(Integer, ForeignKey("empleados.id"))
    fecha = Column(Date)
    trabajaOK = Column(Boolean, default=True)
    horaEntrada = Column(Time, nullable=True)
    horaSalida = Column(Time, nullable=True)
    turnoId = Column(Integer, ForeignKey("turnos_maestros.id"), nullable=True)
    tipoHorario = Column(Enum(TipoHorarioEnum))

    # Relaciones Directas
    empleado = relationship("Empleado", back_populates="horarios")
    turno = relationship("TurnoMaestro", back_populates="horarios")

    # Relación Inversa (1:1 o 1:N con Asistencias). 
    # Como mapea el resultado del día, se define la relación con Asistencias.
    asistencia = relationship("Asistencias", back_populates="horario", uselist=False)