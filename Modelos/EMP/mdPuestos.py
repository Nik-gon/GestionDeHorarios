from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base

class Puesto(Base):
    __tablename__ = "puestos"

    id = Column(Integer, primary_key=True, index=True)
    codigo = Column(String, index=True)
    nombre = Column(String)
    jefe_id = Column(Integer)

    # Relaciones
    # Vincula con la propiedad 'puesto' en mdEmpleados
    empleados = relationship("Empleado", back_populates="puesto")