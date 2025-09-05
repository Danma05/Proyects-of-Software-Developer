from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date
from ..db import get_db
from .. import models, schemas

router = APIRouter(prefix="/api/viviendas", tags=["viviendas"])

def vivienda_disponible(v: models.Vivienda) -> bool:
    hoy = date.today()
    for a in v.arriendos:
        if a.estado == "activo" and a.fecha_inicio <= hoy <= a.fecha_fin:
            return False
    return True

@router.post("/", response_model=schemas.ViviendaOut)
def crear_vivienda(payload: schemas.ViviendaCreate, db: Session = Depends(get_db)):
    v = models.Vivienda(**payload.dict())
    db.add(v); db.commit(); db.refresh(v)
    return schemas.ViviendaOut.from_orm(v).copy(update={"disponible": True})

@router.get("/", response_model=list[schemas.ViviendaOut])
def listar_viviendas(db: Session = Depends(get_db), ciudad: str | None = None, solo_disponibles: bool = False):
    q = db.query(models.Vivienda)
    if ciudad:
        q = q.filter(models.Vivienda.ciudad.ilike(f"%{ciudad}%"))
    viviendas = q.all()
    out = []
    for v in viviendas:
        disp = vivienda_disponible(v)
        if solo_disponibles and not disp:
            continue
        out.append(schemas.ViviendaOut.from_orm(v).copy(update={"disponible": disp}))
    return out

@router.get("/{vivienda_id}", response_model=schemas.ViviendaOut)
def obtener_vivienda(vivienda_id: int, db: Session = Depends(get_db)):
    v = db.query(models.Vivienda).get(vivienda_id)
    if not v:
        raise HTTPException(404, "Vivienda no encontrada")
    return schemas.ViviendaOut.from_orm(v).copy(update={"disponible": vivienda_disponible(v)})
