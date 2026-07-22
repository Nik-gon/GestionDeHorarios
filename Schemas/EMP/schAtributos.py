from pydantic import BaseModel

class AtributoBase(BaseModel):
    codigo: str
    nombre: str
    jefe_id: int

class AtributoCreate(AtributoBase):
    pass

class AtributoOut(AtributoBase):
    id: int

    class Config:
        from_attributes = True