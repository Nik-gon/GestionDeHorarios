from pydantic import BaseModel

class EmpresaBase(BaseModel):
    codigo: int
    nombre: str

class EmpresaCreate(EmpresaBase):
    usuarioID: int

class EmpresaOut(EmpresaBase):
    id: int
    usuarioID: int

    class Config:
        from_attributes = True