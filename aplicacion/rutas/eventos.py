# Archivo inicial para gestión de eventos
"""
=====================================================
Módulo: eventos.py
Descripción:
    Registro de eventos operativos y activación
    del motor de inferencia.
=====================================================
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from base_datos import get_db
from modelos import Evento
from inteligencia import evaluar_evento

router = APIRouter(prefix="/eventos", tags=["Eventos"])

@router.post("/registrar")
def registrar_evento(vehiculo_id: int, ruta_id: int, tipo_evento: str, descripcion: str, db: Session = Depends(get_db)):

    nuevo_evento = Evento(
        vehiculo_id=vehiculo_id,
        ruta_id=ruta_id,
        tipo_evento=tipo_evento,
        descripcion=descripcion
    )

    db.add(nuevo_evento)
    db.commit()

    # Activar sistema experto
    resultado = evaluar_evento(tipo_evento)

    return {
        "mensaje": "Evento registrado",
        "evaluacion_ia": resultado
    }
