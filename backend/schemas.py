from pydantic import BaseModel, field_validator, EmailStr
from typing import List, Optional
from datetime import date

# Importamos los validadores personalizados
from . import validators

# --- Schemas para Cliente ---

class ClienteBase(BaseModel):
    nombre_empresa: str
    contacto_nombre: str
    contacto_telefono: Optional[str] = None
    contacto_email: Optional[EmailStr] = None # Usamos EmailStr para validación automática
    estado: Optional[str] = "Primer Contacto"

    # Validadores a nivel de campo
    _validate_telefono = field_validator('contacto_telefono', check_fields=False)(validators.validate_telefono)

class ClienteCreate(ClienteBase):
    pass

class ClienteUpdate(BaseModel):
    nombre_empresa: Optional[str] = None
    contacto_nombre: Optional[str] = None
    contacto_telefono: Optional[str] = None
    contacto_email: Optional[EmailStr] = None
    estado: Optional[str] = None

    _validate_telefono = field_validator('contacto_telefono', check_fields=False)(validators.validate_telefono)

class Cliente(ClienteBase):
    id: int

    class Config:
        orm_mode = True

# --- Schemas para Cita ---

class CitaBase(BaseModel):
    tipo_cita: str
    fecha: date
    estado: Optional[str] = "Programada"
    cliente_id: int

class CitaCreate(CitaBase):
    # Validador para la fecha al crear
    _validate_fecha = field_validator('fecha', check_fields=False)(validators.validate_fecha_no_pasada)

class CitaUpdate(BaseModel):
    tipo_cita: Optional[str] = None
    fecha: Optional[date] = None
    estado: Optional[str] = None

    # Validador para la fecha al actualizar
    _validate_fecha = field_validator('fecha', check_fields=False)(validators.validate_fecha_no_pasada)

class Cita(CitaBase):
    id: int

    class Config:
        orm_mode = True

# --- Schemas para Paciente ---

class PacienteBase(BaseModel):
    nombre_paciente: str
    receta: Optional[str] = None
    montura: Optional[str] = None
    precio_venta: float
    es_cortesia: Optional[bool] = False
    jornada_id: int

    # Validador para el precio
    _validate_precio = field_validator('precio_venta', check_fields=False)(validators.validate_precio_no_negativo)

class PacienteCreate(PacienteBase):
    pass

class PacienteUpdate(BaseModel):
    nombre_paciente: Optional[str] = None
    receta: Optional[str] = None
    montura: Optional[str] = None
    precio_venta: Optional[float] = None
    es_cortesia: Optional[bool] = None

    # Validador para el precio al actualizar
    _validate_precio = field_validator('precio_venta', check_fields=False)(validators.validate_precio_no_negativo)

class Paciente(PacienteBase):
    id: int

    class Config:
        orm_mode = True
