from pydantic import BaseModel

class LimitesBase(BaseModel):
    tiendasMax: int
    empleadosMax: int
    empresasMax: int
    turnosMax: int

class LimitesCreate(LimitesBase):
    usuarioID: int

class LimitesOut(LimitesBase):
    id: int
    usuarioID: int

    class Config:
        from_attributes = True