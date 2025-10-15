from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from Config.database import Base

class Clase(Base):
    __tablename__ = "clases"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, index=True)

    materias = relationship("Materia", back_populates="clase")


class Materia(Base):
    __tablename__ = "materias"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    clase_id = Column(Integer, ForeignKey("clases.id"))

    clase = relationship("Clase", back_populates="materias")
