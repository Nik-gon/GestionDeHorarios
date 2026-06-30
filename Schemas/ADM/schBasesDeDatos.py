from pydantic import BaseModel

class BasesDeDatosBase(BaseModel):
    nombreBD: str
    codigoCliente: str

class BasesDeDatosCreate(BasesDeDatosBase):
    usuarioID: int
    empresaID: int

class BasesDeDatosOut(BasesDeDatosBase):
    id: int
    usuarioID: int
    empresaID: int

    class Config:
        from_attributes = True