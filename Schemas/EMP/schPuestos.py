from pydantic import BaseModel

class PuestoBase(BaseModel):
    codigo: str
    nombre: str
    jefe_id: int

class PuestoCreate(PuestoBase):
    pass

class PuestoOut(PuestoBase):
    id: int

    class Config:
        from_attributes = True