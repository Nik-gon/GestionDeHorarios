from sqlalchemy import Column, Integer, Numeric, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from database import Base
from mdEnums import TipoFichadaEnum  # <-- Importamos la "numeración/enumeración"

class Fichadas(Base):
    __tablename__ = "fichadas"

    id = Column(Integer, primary_key=True, index=True)
    empleadoId = Column(Integer, ForeignKey("empleados.id"))
    tiendaId = Column(Integer, ForeignKey("tiendas.id"))
    escaneoTimer = Column(DateTime)
    tipo = Column(Enum(TipoFichadaEnum)) # <-- Así se aplica la enumeración estricta
    latitudEscaneo = Column(Numeric(9, 6))
    longitudEescaneo = Column(Numeric(9, 6))

    # Relaciones
    empleado = relationship("Empleado", back_populates="fichadas")
    tienda = relationship("Tienda", back_populates="fichadas")