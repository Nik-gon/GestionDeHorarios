from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. URL de la Base de Datos Principal (ADMIN)
SQLALCHEMY_DATABASE_URL = "sqlite:///./admin.db"

# 2. Creamos el Engine
# El 'check_same_thread' es solo necesario para SQLite
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# 3. Fábrica de sesiones
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. La Base que heredarán todos tus modelos
Base = declarative_base()

# 5. Función para obtener la DB (Dependency Injection para FastAPI)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()