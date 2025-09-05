from sqlalchemy import Column, Integer, String, Date, ForeignKey, Float, Text, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from .db import Base

class Vivienda(Base):
    __tablename__ = "viviendas"
    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(120), nullable=False)
    direccion = Column(String(200), nullable=False)
    ciudad = Column(String(100), nullable=False)
    precio_mensual = Column(Float, nullable=False)
    area_m2 = Column(Float, nullable=True)
    habitaciones = Column(Integer, default=1)
    banos = Column(Integer, default=1)
    descripcion = Column(Text, nullable=True)
    creada_en = Column(DateTime, default=datetime.utcnow)
    arriendos = relationship("Arriendo", back_populates="vivienda", cascade="all, delete-orphan")

class Inquilino(Base):
    __tablename__ = "inquilinos"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(120), nullable=False)
    documento = Column(String(50), unique=True, nullable=False)
    telefono = Column(String(50), nullable=True)
    email = Column(String(120), nullable=True)
    arriendos = relationship("Arriendo", back_populates="inquilino")

class Arriendo(Base):
    __tablename__ = "arriendos"
    id = Column(Integer, primary_key=True, index=True)
    vivienda_id = Column(Integer, ForeignKey("viviendas.id"), nullable=False)
    inquilino_id = Column(Integer, ForeignKey("inquilinos.id"), nullable=False)
    fecha_inicio = Column(Date, nullable=False)
    fecha_fin = Column(Date, nullable=False)
    valor_mensual = Column(Float, nullable=False)
    estado = Column(String(20), default="activo")  # activo|finalizado|cancelado
    vivienda = relationship("Vivienda", back_populates="arriendos")
    inquilino = relationship("Inquilino", back_populates="arriendos")
