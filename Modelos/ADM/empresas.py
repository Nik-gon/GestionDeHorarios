from sqlalchemy import Column, Integer, String, Date, Time, Float, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy import MetaData
from database import Base

class Empresas(Base):
    __tablename__ = "empresas"

    id = Column(Integer, primary_key=True)
    codigo = Column(Integer, unique=True)
    nombre = Column(String, unique=True)

    # Vinculación: Una empresa pertenece a un Usuario
    usuarioID = Column(Integer, ForeignKey("usuarios.id"))
    usuario = relationship("Usuario", back_populates="empresas")
    
    # Si una empresa todavía tiene muchas bases de datos:
    bases_datos = relationship("BasesDeDatos", back_populates="empresa")
