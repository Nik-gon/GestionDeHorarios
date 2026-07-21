from sqlalchemy import Column, Integer, Date, Time, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class TicketsEmpleado(Base):
    __tablename__ = "tickets_empleado"

    id = Column(Integer, primary_key=True, index=True)
    empleadoId = Column(Integer, ForeignKey("empleados.id"))
    fecha = Column(Date)
    horaEntrada = Column(Time, nullable=True)
    horaSalida = Column(Time, nullable=True)
    horasTrabajadas = Column(Numeric(5, 2), nullable=True) # Soporta horas decimales como 8.5

    # Relaciones
    empleado = relationship("Empleado", back_populates="tickets")
    asistencia = relationship("Asistencias", back_populates="ticket", uselist=False)