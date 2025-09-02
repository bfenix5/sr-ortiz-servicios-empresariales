# backend/validators.py

import re
from datetime import date
from typing import Optional
from pydantic import validator, EmailStr

def validate_fecha_no_pasada(v: date) -> date:
    """Valida que la fecha no sea en el pasado."""
    if v < date.today():
        raise ValueError("La fecha de la cita no puede ser en el pasado.")
    return v

def validate_precio_no_negativo(v: float) -> float:
    """Valida que el precio no sea un número negativo."""
    if v < 0:
        raise ValueError("El precio no puede ser negativo.")
    return v

def validate_telefono(v: Optional[str]) -> Optional[str]:
    """Valida que el número de teléfono tenga un formato simple.
       Permite números, espacios, guiones y el símbolo +.
    """
    if v is None:
        return v
    if not re.match(r"^[\d\s\-()+]*$", v):
        raise ValueError("El número de teléfono contiene caracteres no válidos.")
    return v
