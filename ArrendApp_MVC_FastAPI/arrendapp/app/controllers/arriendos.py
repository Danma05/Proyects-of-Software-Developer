from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import get_db
from .. import models, schemas

router = APIRouter(prefix="/api/arriendos", tags=["arriendos"])

@router.post("/", response_model=schemas.ArriendoOut)
def crear_arriendo(payload: schemas.ArriendoCreate, db: Session = Depends(get_db)):
    v = db.query(models.Vivienda).get(payload.vivienda_id)
    i = db.query(models.Inquilino).get(payload.inquilino_id)
    if not v or not i:
        raise HTTPException(400, "Vivienda o Inquilino inválido")
    a = models.Arriendo(**payload.dict())
    db.add(a); db.commit(); db.refresh(a)
    return a

@router.get("/", response_model=list[schemas.ArriendoOut])
def listar_arriendos(db: Session = Depends(get_db)):
    return db.query(models.Arriendo).all()

@router.patch("/{arriendo_id}/finalizar", response_model=schemas.ArriendoOut)
def finalizar_arriendo(arriendo_id: int, db: Session = Depends(get_db)):
    a = db.query(models.Arriendo).get(arriendo_id)
    if not a:
        raise HTTPException(404, "Arriendo no encontrado")
    a.estado = "finalizado"
    db.commit(); db.refresh(a)
    return a
