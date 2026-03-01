"""
=====================================================
Módulo: rutas_logisticas.py
Descripción:
    Gestión segura de rutas logísticas.
=====================================================
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from base_datos import get_db
from modelos import Ruta

router = APIRouter(prefix="/rutas", tags=["Rutas"])

@router.post("/crear")
def crear_ruta(origen: str, destino: str, distancia_km: float, db: Session = Depends(get_db)):

    nueva_ruta = Ruta(
        origen=origen,
        destino=destino,
        distancia_km=distancia_km,
        riesgo_estimado="MEDIO"
    )

    db.add(nueva_ruta)
    db.commit()

    return {"mensaje": "Ruta creada correctamente"}

@router.get("/")
def listar_rutas(db: Session = Depends(get_db)):
    return db.query(Ruta).all()