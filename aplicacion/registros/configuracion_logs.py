# Archivo inicial para configuración de logs
"""
=====================================================
Módulo: configuracion_logs.py
Sistema: SISMARL-JAL
Descripción:
    Configuración centralizada de logs de seguridad
    y auditoría del sistema.
=====================================================
"""

import logging
import os
from logging.handlers import RotatingFileHandler

# Crear carpeta logs si no existe
if not os.path.exists("logs"):
    os.makedirs("logs")

# Configuración del logger principal
logger = logging.getLogger("SISMARL")
logger.setLevel(logging.INFO)

# Formato estructurado
formato = logging.Formatter(
    fmt="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# Archivo rotativo (evita crecimiento infinito)
handler_archivo = RotatingFileHandler(
    "logs/sismarl.log",
    maxBytes=5_000_000,  # 5MB
    backupCount=5
)

handler_archivo.setFormatter(formato)

# Handler consola (solo desarrollo)
handler_consola = logging.StreamHandler()
handler_consola.setFormatter(formato)

logger.addHandler(handler_archivo)
logger.addHandler(handler_consola)

def obtener_logger():
    """
    Devuelve el logger configurado.
    """
    return logger