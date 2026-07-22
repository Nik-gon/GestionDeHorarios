from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Empleado(Base):
    __tablename__ = "empleados"

    id = Column(Integer, primary_key=True, index=True)
    legajo = Column(String, index=True)
    nombre = Column(String)
    numDoc = Column(String, unique=True)
    telefono = Column(String, nullable=True)
    
    # Claves foráneas para conectar con Tienda y Puesto
    tiendaId = Column(Integer, ForeignKey("tiendas.id"))
    puesto_id = Column(Integer, ForeignKey("puestos.id"))
    
    fullTimeOK = Column(Boolean, default=True)
    activoOK = Column(Boolean, default=True)

    # Relaciones Directas (Muchos a Uno)
    tienda = relationship("Tienda", back_populates="empleados")
    puesto = relationship("Puesto", back_populates="empleados")

    # Relaciones Inversas (Uno a Muchos)
    horarios = relationship("Horario", back_populates="empleado")
    fichadas = relationship("Fichadas", back_populates="empleado")
    tickets = relationship("TicketsEmpleado", back_populates="empleado")
    atributos_vinculados = relationship("AtributoEmpleado", back_populates="empleado", cascade="all, delete-orphan")