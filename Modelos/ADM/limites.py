from sqlalchemy import Column, Integer, String, Date, Time, Float, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy import MetaData
from database import Base

class Limites(Base):
    __tablename__ = "limites"

    id = Column(Integer, primary_key=True)
    tiendasMax = Column(Integer)
    empleadosMax = Column(Integer)
    empresasMax = Column(Integer)
    turnosMax = Column(Integer)

    # Vinculación: Una empresa pertenece a un Usuario
    usuarioID = Column(Integer, ForeignKey("usuarios.id"))
    usuario = relationship("Usuario", back_populates="limites")

