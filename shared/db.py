from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# CAMBIA ESTO por tu usuario y contraseña de Postgres
# formato: postgresql://usuario:password@localhost/nombre_db
CONNECTION_URL = "mysql+pymysql://root:root@localhost:3306/devmanger"

engine = create_engine(CONNECTION_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependencia que usaremos en las rutas para abrir/cerrar la DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()