# Este es el punto de entrada principal para nuestra aplicación FastAPI.
# Aquí definiremos las rutas (endpoints) y la lógica de negocio.

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from fastapi.middleware.cors import CORSMiddleware

# Importamos los modelos, schemas y la sesión de la base de datos
from .database import init_db, SessionLocal
from . import models, schemas

app = FastAPI(
    title="Gestor de Jornadas Oftalmológicas",
    description="API para gestionar clientes, citas y pacientes.",
    version="0.1.0"
)

# Configuración de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite todos los orígenes, para desarrollo.
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos los métodos (GET, POST, etc.)
    allow_headers=["*"],  # Permite todos los encabezados.
)

@app.on_event("startup")
def on_startup():
    print("Iniciando la aplicación y la base de datos...")
    init_db()
    print("¡Listo!")

# Dependencia para obtener la sesión de la base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    """Endpoint de bienvenida para verificar que la API está funcionando."""
    return {"mensaje": "Bienvenido al Gestor de Jornadas Oftalmológicas"}

# --- Endpoints para Clientes ---

@app.post("/clientes/", response_model=schemas.Cliente)
def create_cliente(cliente: schemas.ClienteCreate, db: Session = Depends(get_db)):
    """Crea un nuevo cliente (empresa)."""
    db_cliente = models.Cliente(**cliente.dict())
    db.add(db_cliente)
    db.commit()
    db.refresh(db_cliente)
    return db_cliente

@app.get("/clientes/", response_model=List[schemas.Cliente])
def read_clientes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Obtiene una lista de todos los clientes."""
    clientes = db.query(models.Cliente).offset(skip).limit(limit).all()
    return clientes

@app.get("/clientes/{cliente_id}", response_model=schemas.Cliente)
def read_cliente(cliente_id: int, db: Session = Depends(get_db)):
    """Obtiene los detalles de un cliente específico."""
    db_cliente = db.query(models.Cliente).filter(models.Cliente.id == cliente_id).first()
    if db_cliente is None:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return db_cliente

@app.put("/clientes/{cliente_id}", response_model=schemas.Cliente)
def update_cliente(cliente_id: int, cliente: schemas.ClienteUpdate, db: Session = Depends(get_db)):
    """Actualiza la información de un cliente."""
    db_cliente = db.query(models.Cliente).filter(models.Cliente.id == cliente_id).first()
    if db_cliente is None:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    
    update_data = cliente.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_cliente, key, value)

    db.commit()
    db.refresh(db_cliente)
    return db_cliente

@app.delete("/clientes/{cliente_id}", response_model=schemas.Cliente)
def delete_cliente(cliente_id: int, db: Session = Depends(get_db)):
    """Elimina un cliente."""
    db_cliente = db.query(models.Cliente).filter(models.Cliente.id == cliente_id).first()
    if db_cliente is None:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    
    db.delete(db_cliente)
    db.commit()
    # No se puede retornar el objeto eliminado ya que la sesión se cierra.
    # Retornamos un diccionario con los datos del objeto eliminado.
    return db_cliente

# --- Endpoints para Citas ---

@app.post("/citas/", response_model=schemas.Cita)
def create_cita(cita: schemas.CitaCreate, db: Session = Depends(get_db)):
    """Crea una nueva cita y la asocia a un cliente."""
    # Verificar que el cliente existe
    db_cliente = db.query(models.Cliente).filter(models.Cliente.id == cita.cliente_id).first()
    if db_cliente is None:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    
    db_cita = models.Cita(**cita.dict())
    db.add(db_cita)
    db.commit()
    db.refresh(db_cita)
    return db_cita

@app.get("/citas/", response_model=List[schemas.Cita])
def read_citas(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Obtiene una lista de todas las citas."""
    citas = db.query(models.Cita).offset(skip).limit(limit).all()
    return citas

@app.get("/citas/{cita_id}", response_model=schemas.Cita)
def read_cita(cita_id: int, db: Session = Depends(get_db)):
    """Obtiene los detalles de una cita específica."""
    db_cita = db.query(models.Cita).filter(models.Cita.id == cita_id).first()
    if db_cita is None:
        raise HTTPException(status_code=404, detail="Cita no encontrada")
    return db_cita

@app.put("/citas/{cita_id}", response_model=schemas.Cita)
def update_cita(cita_id: int, cita: schemas.CitaUpdate, db: Session = Depends(get_db)):
    """Actualiza la información de una cita."""
    db_cita = db.query(models.Cita).filter(models.Cita.id == cita_id).first()
    if db_cita is None:
        raise HTTPException(status_code=404, detail="Cita no encontrada")
    
    update_data = cita.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_cita, key, value)

    db.commit()
    db.refresh(db_cita)
    return db_cita

@app.delete("/citas/{cita_id}", response_model=schemas.Cita)
def delete_cita(cita_id: int, db: Session = Depends(get_db)):
    """Elimina una cita."""
    db_cita = db.query(models.Cita).filter(models.Cita.id == cita_id).first()
    if db_cita is None:
        raise HTTPException(status_code=404, detail="Cita no encontrada")
    
    # --- Endpoints para Pacientes ---

@app.post("/pacientes/", response_model=schemas.Paciente)
def create_paciente(paciente: schemas.PacienteCreate, db: Session = Depends(get_db)):
    """Crea un nuevo paciente y lo asocia a una jornada (cita)."""
    # Verificar que la jornada (cita) existe
    db_cita = db.query(models.Cita).filter(models.Cita.id == paciente.jornada_id).first()
    if db_cita is None:
        raise HTTPException(status_code=404, detail="Jornada (Cita) no encontrada")
    
    db_paciente = models.Paciente(**paciente.dict())
    db.add(db_paciente)
    db.commit()
    db.refresh(db_paciente)
    return db_paciente

@app.get("/pacientes/", response_model=List[schemas.Paciente])
def read_pacientes(skip: int = 0, limit: int = 100, jornada_id: Optional[int] = None, db: Session = Depends(get_db)):
    """Obtiene una lista de todos los pacientes, opcionalmente filtrados por jornada_id."""
    query = db.query(models.Paciente)
    if jornada_id:
        query = query.filter(models.Paciente.jornada_id == jornada_id)
    pacientes = query.offset(skip).limit(limit).all()
    return pacientes

@app.get("/pacientes/{paciente_id}", response_model=schemas.Paciente)
def read_paciente(paciente_id: int, db: Session = Depends(get_db)):
    """Obtiene los detalles de un paciente específico."""
    db_paciente = db.query(models.Paciente).filter(models.Paciente.id == paciente_id).first()
    if db_paciente is None:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")
    return db_paciente

@app.put("/pacientes/{paciente_id}", response_model=schemas.Paciente)
def update_paciente(paciente_id: int, paciente: schemas.PacienteUpdate, db: Session = Depends(get_db)):
    """Actualiza la información de un paciente."""
    db_paciente = db.query(models.Paciente).filter(models.Paciente.id == paciente_id).first()
    if db_paciente is None:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")
    
    update_data = paciente.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_paciente, key, value)

    db.commit()
    db.refresh(db_paciente)
    return db_paciente

@app.delete("/pacientes/{paciente_id}", response_model=schemas.Paciente)
def delete_paciente(paciente_id: int, db: Session = Depends(get_db)):
    """Elimina un paciente."""
    db_paciente = db.query(models.Paciente).filter(models.Paciente.id == paciente_id).first()
    if db_paciente is None:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")
    
    db.delete(db_paciente)
    db.commit()
    return db_paciente
