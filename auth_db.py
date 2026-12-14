from datetime import datetime, timedelta, timezone
import os
from dotenv import load_dotenv
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
import jwt
import pymysql

load_dotenv()

CLAVE = os.getenv("CLAVE_SECRETA")
ALGORITMO = "HS256"
seguridad = HTTPBearer()

def conectar():
  return pymysql.connect(
      host=os.getenv("DB_HOST"),
      port=int(os.getenv("DB_PORT", 3306)),
      user=os.getenv("DB_USER"),
      password=os.getenv("DB_PASSWORD"),
      database=os.getenv("DB_NAME"),
      ssl={"ssl": {}},
      cursorclass=pymysql.cursors.DictCursor,
  )

def buscar_usuario_login(username: str, psw: str):
    conexion = conectar()
    try:
        with conexion.cursor() as cursor:
            sql = """
                SELECT id, username, nombres
                FROM usuario
                WHERE username = %s AND psw = SHA2(%s, 256)
            """
            cursor.execute(sql, (username, psw))
            return cursor.fetchone()
    finally:
        conexion.close()


def buscar_usuario_por_id(user_id: int):
    conexion = conectar()
    try:
        with conexion.cursor() as cursor:
            sql = """
                SELECT id, username, nombres
                FROM usuario
                WHERE id = %s
            """
            cursor.execute(sql, (user_id,))
            return cursor.fetchone()
    finally:
        conexion.close()


def crear_token(usuario: dict) -> str:
    payload = {
        "sub": usuario["username"],
        "id": usuario["id"],
        "exp": datetime.now(timezone.utc) + timedelta(hours=2),
    }
    return jwt.encode(payload, CLAVE, algorithm=ALGORITMO)


def verificar_token(
    credenciales: HTTPAuthorizationCredentials = Depends(seguridad),
):
    try:
        return jwt.decode(
            credenciales.credentials, CLAVE, algorithms=[ALGORITMO]
        )
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Token inválido o vencido")