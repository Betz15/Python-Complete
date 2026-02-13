# main.py - API FastAPI completa
# Para verificación de tablas
import os
from datetime import timedelta

from auth import ACCESS_TOKEN_EXPIRE_MINUTES, create_access_token
# Importaciones locales
from basededatos import Base, Pedido, Usuario, engine, get_db
from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from schemas import OrderCreate, OrderResponse
from sqlalchemy.orm import Session

# Configurar autenticación
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# Crear aplicación
app = FastAPI(
    title="Gestión de Pedidos - Lab 9",
    description="API RESTful para gestión de pedidos con autenticación JWT",
    version="1.0.0",
)

# 1. Crear todas las tablas
try:
    Base.metadata.create_all(bind=engine)
    print(" Tablas de base de datos creadas en 'mi_laboratorio_9.db'")

    # Verificar creación
    import sqlite3

    conn = sqlite3.connect("mi_laboratorio_9.db")
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tablas = cursor.fetchall()
    conn.close()

    print(f" Tablas disponibles: {[t[0] for t in tablas]}")

except Exception as e:
    print(f" Error creando tablas: {e}")

# 2. Crear usuario inicial si no existe
try:
    db = next(get_db())
    if db.query(Usuario).filter_by(nombre="Betzabet").first() is None:
        usuario_inicial = Usuario(nombre="Betzabet", email="betzabet@axity.com")
        db.add(usuario_inicial)
        db.commit()
        print(" Usuario 'Betzabet' creado")
    db.close()
except Exception as e:
    print(f"⚠  Error creando usuario inicial: {e}")


@app.get("/")
def root():
    """Página de inicio"""
    return {
        "mensaje": "¡API de Gestión de Pedidos activa!",
        "autor": "Betzabet",
        "empresa": "Mera",
        "endpoints": [
            {"GET /": "Esta página"},
            {"POST /token": "Obtener token JWT"},
            {"POST /orders/": "Crear nuevo pedido"},
            {"GET /debug/db": "Ver estado de la base de datos"},
        ],
    }


@app.post("/token")
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    """Obtener token de acceso JWT"""
    print(f" Intento de login: {form_data.username}")

    # Credenciales fijas para el laboratorio
    if form_data.username == "betzabet" and form_data.password == "axity123":
        token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": form_data.username}, expires_delta=token_expires
        )
        print("Login exitoso")
        return {"access_token": access_token, "token_type": "bearer"}

    print("Credenciales incorrectas")
    raise HTTPException(
        status_code=401,
        detail="Credenciales incorrectas",
        headers={"WWW-Authenticate": "Bearer"},
    )


@app.post("/orders/", response_model=OrderResponse)
def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme),
):
    """Crear un nuevo pedido para el usuario Betzabet"""
    print(f"Creando pedido: {order.description}")

    # 1. Obtener usuario Betzabet (siempre existe)
    usuario = db.query(Usuario).filter_by(nombre="Betzabet").first()

    if not usuario:
        # Crear si por alguna razón no existe
        usuario = Usuario(nombre="Betzabet", email="betzabet@axity.com")
        db.add(usuario)
        db.commit()
        db.refresh(usuario)
        print("Usuario Betzabet creado")

    # 2. Crear el pedido
    nuevo_pedido = Pedido(total=0.0, usuario_id=usuario.id)

    db.add(nuevo_pedido)
    db.commit()
    db.refresh(nuevo_pedido)

    print(f" Pedido #{nuevo_pedido.id} creado exitosamente")

    # 3. Responder
    return {
        "id": nuevo_pedido.id,
        "customer_name": usuario.nombre,
        "description": order.description or "Pedido sin descripción",
        "status": "Guardado exitosamente en la base de datos",
    }


@app.get("/debug/db")
def debug_database():
    """Endpoint para depuración - ver estado de la base de datos"""
    import sqlite3
    from datetime import datetime

    db_file = "mi_laboratorio_9.db"

    if not os.path.exists(db_file):
        return {"error": "Archivo de base de datos no encontrado"}

    conn = sqlite3.connect(db_file)
    cursor = conn.cursor()

    resultado = {
        "archivo": db_file,
        "tamaño_bytes": os.path.getsize(db_file),
        "fecha_verificacion": datetime.now().isoformat(),
        "tablas": [],
    }

    # Obtener todas las tablas
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tablas = cursor.fetchall()

    for tabla_info in tablas:
        tabla = tabla_info[0]

        # Contar registros
        cursor.execute(f"SELECT COUNT(*) FROM {tabla};")
        count = cursor.fetchone()[0]

        # Obtener estructura
        cursor.execute(f"PRAGMA table_info({tabla});")
        estructura = cursor.fetchall()

        # Obtener algunos datos
        cursor.execute(f"SELECT * FROM {tabla} LIMIT 10;")
        datos = cursor.fetchall()

        resultado["tablas"].append(
            {
                "nombre": tabla,
                "registros": count,
                "columnas": [{"nombre": col[1], "tipo": col[2]} for col in estructura],
                "datos_ejemplo": datos,
            }
        )

    conn.close()
    return resultado
