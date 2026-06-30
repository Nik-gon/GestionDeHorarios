from sqlalchemy import Column, Integer, String, Date, Time, Float, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy import MetaData
from database import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True)
    tipoDoc = Column(Integer)
    numDoc = Column(String, unique=True)
    planPagoOK= Column(Boolean)
    telefono = Column(String)
    password = Column(String)

    # Relaciones: Un usuario "tiene" todo lo siguiente
    limites = relationship("Limites", back_populates="usuario", uselist=False)
    empresas = relationship("Empresas", back_populates="usuario")
    bases_de_datos = relationship("BasesDeDatos", back_populates="usuario")