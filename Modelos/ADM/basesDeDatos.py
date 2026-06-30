from sqlalchemy import Column, Integer, String, Date, Time, Float, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy import MetaData
from database import Base

class BasesDeDatos(Base):
    __tablename__ = "basesDeDatos"

    id = Column(Integer, primary_key=True)
    nombreBD = Column(String, unique=True)
    codigoCliente = Column(String, unique=True)

    # Vinculaciones
    usuarioID = Column(Integer, ForeignKey("usuarios.id"))
    empresaID = Column(Integer, ForeignKey("empresas.id"))
    # Relaciones
    usuario = relationship("Usuario", back_populates="bases_de_datos")
    empresa = relationship("Empresas", back_populates="bases_datos")