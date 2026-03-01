"""
=====================================================
Módulo: usuarios.py
Descripción:
    API de gestión de usuarios con autenticación segura.
=====================================================
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from seguridad import obtener_logger
from seguridad import crear_token, verificar_password, hash_password
from base_datos import get_db
from modelos import Usuario

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])
logger = obtener_logger()

# ===============================
# REGISTRO DE USUARIO
# ===============================

@router.post("/registro")
def registrar_usuario(nombre: str, correo: str, password: str, db: Session = Depends(get_db)):

    usuario_existente = db.query(Usuario).filter(Usuario.correo == correo).first()

    if usuario_existente:
        raise HTTPException(status_code=400, detail="El usuario ya existe")

    nuevo_usuario = Usuario(
        nombre=nombre,
        correo=correo,
        password_hash=hash_password(password),
        rol_id=3  # Operador por defecto
    )

    db.add(nuevo_usuario)
    db.commit()

    logger.info(f"Nuevo usuario registrado: {correo}")

    return {"mensaje": "Usuario registrado correctamente"}


# ===============================
# LOGIN SEGURO
# ===============================

@router.post("/login")
def login(correo: str, password: str, db: Session = Depends(get_db)):

    usuario = db.query(Usuario).filter(Usuario.correo == correo).first()

    if not usuario:
        logger.warning(f"Intento login con usuario inexistente: {correo}")
        raise HTTPException(status_code=401, detail="Credenciales inválidas")

    if usuario.bloqueado:
        raise HTTPException(status_code=403, detail="Cuenta bloqueada")

    if not verificar_password(password, usuario.password_hash):

        usuario.intentos_fallidos += 1

        if usuario.intentos_fallidos >= 5:
            usuario.bloqueado = True
            logger.error(f"Cuenta bloqueada por fuerza bruta: {correo}")

        db.commit()
        raise HTTPException(status_code=401, detail="Credenciales inválidas")

    usuario.intentos_fallidos = 0
    db.commit()

    token = crear_token({"sub": usuario.correo, "rol": usuario.rol_id})

    logger.info(f"Login exitoso: {correo}")

    return {"access_token": token}