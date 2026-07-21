from pydantic import BaseModel

class AtributoEmpleadoBase(BaseModel):
    empleadoId: int
    atributoId: int
    incidencia: float

class AtributoEmpleadoCreate(AtributoEmpleadoBase):
    pass

class AtributoEmpleadoOut(AtributoEmpleadoBase):
    id: int

    class Config:
        from_attributes = True