from pydantic import BaseModel
from typing import List

class MateriaBase(BaseModel):
    nombre: str
    clase_id: int

class MateriaCreate(MateriaBase):
    pass

class Materia(MateriaBase):
    id: int

    class Config:
        from_attributes = True

class ClaseBase(BaseModel):
    nombre: str

class ClaseCreate(ClaseBase):
    pass

class Clase(ClaseBase):
    id: int
    materias: List[Materia] = []

    class Config:
        from_attributes = True
