from pydantic import BaseModel
from datetime import date
from typing import Optional

class ViviendaBase(BaseModel):
    titulo: str
    direccion: str
    ciudad: str
    precio_mensual: float
    area_m2: Optional[float] = None
    habitaciones: Optional[int] = 1
    banos: Optional[int] = 1
    descripcion: Optional[str] = None

class ViviendaCreate(ViviendaBase):
    pass

class ViviendaOut(ViviendaBase):
    id: int
    disponible: bool
    class Config:
        orm_mode = True

class InquilinoBase(BaseModel):
    nombre: str
    documento: str
    telefono: Optional[str] = None
    email: Optional[str] = None

class InquilinoCreate(InquilinoBase):
    pass

class InquilinoOut(InquilinoBase):
    id: int
    class Config:
        orm_mode = True

class ArriendoBase(BaseModel):
    vivienda_id: int
    inquilino_id: int
    fecha_inicio: date
    fecha_fin: date
    valor_mensual: float
    estado: str = "activo"

class ArriendoCreate(ArriendoBase):
    pass

class ArriendoOut(ArriendoBase):
    id: int
    class Config:
        orm_mode = True
