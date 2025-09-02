from sqlalchemy import Column, Integer, String, Float, Boolean, Date, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, index=True)
    nombre_empresa = Column(String, index=True)
    contacto_nombre = Column(String)
    contacto_telefono = Column(String)
    contacto_email = Column(String)
    estado = Column(String, default="Primer Contacto") # Ej: Primer Contacto, Cita Agendada, Aceptado

    citas = relationship("Cita", back_populates="cliente")

class Cita(Base):
    __tablename__ = "citas"

    id = Column(Integer, primary_key=True, index=True)
    tipo_cita = Column(String) # "Presentación" o "Jornada de Servicio"
    fecha = Column(Date)
    estado = Column(String, default="Programada") # Ej: Programada, Realizada, Cancelada
    cliente_id = Column(Integer, ForeignKey("clientes.id"))

    cliente = relationship("Cliente", back_populates="citas")
    pacientes = relationship("Paciente", back_populates="jornada")

class Paciente(Base):
    __tablename__ = "pacientes"

    id = Column(Integer, primary_key=True, index=True)
    nombre_paciente = Column(String)
    receta = Column(String)
    montura = Column(String)
    precio_venta = Column(Float)
    es_cortesia = Column(Boolean, default=False)
    jornada_id = Column(Integer, ForeignKey("citas.id"))

    jornada = relationship("Cita", back_populates="pacientes")
