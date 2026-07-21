from sqlalchemy import Column, Integer, String, Boolean, Numeric
from sqlalchemy.orm import relationship
from database import Base

class Tienda(Base):
    __tablename__ = "tiendas"

    id = Column(Integer, primary_key=True, index=True)
    codigo = Column(String, index=True)
    nombre = Column(String)
    calle = Column(String)
    numero = Column(Integer)
    detalles = Column(String, nullable=True)
    jefe_id = Column(Integer)
    latitud = Column(Numeric(9, 6))  # <-- Así se aplica la precisión de 6 decimales
    longitud = Column(Numeric(9, 6))
    qrSecret = Column(String)
    GPSOK = Column(Boolean, default=False)

    # Relaciones
    # Vincula con las propiedades inversas en mdEmpleados y mdFichada
    empleados = relationship("Empleado", back_populates="tienda")
    fichadas = relationship("Fichadas", back_populates="tienda")