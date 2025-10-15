from fastapi import APIRouter, Depends
from typing import List
from sqlalchemy.orm import Session
from Config.database import SessionLocal
from Models.Models import models, schemas

router = APIRouter()

# Dependencia para obtener la DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Crear Clase
@router.post("/clases/", response_model=schemas.Clase)
def crear_clase(clase: schemas.ClaseCreate, db: Session = Depends(get_db)):
    db_clase = models.Clase(nombre=clase.nombre)
    db.add(db_clase)
    db.commit()
    db.refresh(db_clase)
    return db_clase

# Crear Materia
@router.post("/materias/", response_model=schemas.Materia)
def crear_materia(materia: schemas.MateriaCreate, db: Session = Depends(get_db)):
    db_materia = models.Materia(nombre=materia.nombre, clase_id=materia.clase_id)
    db.add(db_materia)
    db.commit()
    db.refresh(db_materia)
    return db_materia

# Obtener clases con materias
@router.get("/clases/", response_model=List[schemas.Clase])
def leer_clases(db: Session = Depends(get_db)):
    return db.query(models.Clase).all()
