# En este archivo configuraremos la conexión a la base de datos.
# Soporta PostgreSQL para producción (a través de una variable de entorno)
# y SQLite para desarrollo local.

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .models import Base

# 1. Configuración de la Base de Datos
# Render (o cualquier servicio de hosting) proveerá la URL de la base de datos en una variable de entorno.
DATABASE_URL = os.getenv("DATABASE_URL")

# Si la variable de entorno existe, la usamos (producción).
# Si no, usamos la base de datos local SQLite (desarrollo).
if DATABASE_URL:
    # Las URLs de PostgreSQL en Render a veces empiezan con postgres://, 
    # SQLAlchemy prefiere postgresql://. Lo corregimos.
    if DATABASE_URL.startswith("postgres://"):
        DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)
    engine = create_engine(DATABASE_URL)
else:
    print("ADVERTENCIA: No se encontró DATABASE_URL. Usando base de datos SQLite local: ./jornadas.db")
    SQLITE_URL = "sqlite:///./jornadas.db"
    engine = create_engine(
        SQLITE_URL, connect_args={"check_same_thread": False} # Necesario solo para SQLite
    )

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 2. Función para crear la base de datos y las tablas
def init_db():
    Base.metadata.create_all(bind=engine)
