from fastapi import FastAPI
from database import engine, Base
import Modelos.ADM # Esto dispara los __init__ que configuramos y carga las relaciones
from Routers.ADM import rtUsuarios, rtEmpresas, rtLimites, rtBasesDeDatos, rtAuth
# Esta línea crea físicamente las tablas en database_admin.db
Base.metadata.create_all(bind=engine)

APP = FastAPI()

APP.include_router(rtAuth.router)
APP.include_router(rtUsuarios.router)
APP.include_router(rtEmpresas.router)
APP.include_router(rtLimites.router)
APP.include_router(rtBasesDeDatos.router)

@APP.get('/')
def home():
    return {"status": "DB Admin conectada y tablas creadas"}