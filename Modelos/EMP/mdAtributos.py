from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base

class Atributo(Base):
    __tablename__ = "atributos"

    id = Column(Integer, primary_key=True, index=True)
    codigo = Column(String, index=True)
    nombre = Column(String)
    jefe_id = Column(Integer)

    # Relación uno a muchos con la tabla intermedia
    empleados_vinculados = relationship("AtributoEmpleado", back_populates="atributo", cascade="all, delete-orphan")