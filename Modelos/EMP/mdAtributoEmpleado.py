from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class AtributoEmpleado(Base):
    __tablename__ = "atributo_empleado"

    id = Column(Integer, primary_key=True, index=True)
    
    # Claves foráneas con eliminación en cascada automática
    empleadoId = Column(Integer, ForeignKey("empleados.id", ondelete="CASCADE"), index=True)
    atributoId = Column(Integer, ForeignKey("atributos.id", ondelete="CASCADE"), index=True)
    incidencia = Column(float)

    # Relaciones directas (Muchos a Uno hacia los extremos)
    empleado = relationship("Empleado", back_populates="atributos_vinculados")
    atributo = relationship("Atributo", back_populates="empleados_vinculados")