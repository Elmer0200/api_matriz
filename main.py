from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel
from auth_db import (
    buscar_usuario_login,
    buscar_usuario_por_id,
    crear_token,
    verificar_token,
)
from matrices import MatricesEntrada, multiplicar

app = FastAPI(title="API Multiplicación de Matrices")


class LoginDatos(BaseModel):
    username: str
    psw: str


@app.post("/login")
def login(datos: LoginDatos):
    usuario = buscar_usuario_login(datos.username, datos.psw)
    if not usuario:
        raise HTTPException(
            status_code=401, detail="Usuario o contraseña incorrectos"
        )

    token = crear_token(usuario)
    return {"access_token": token, "token_type": "bearer"}


@app.post("/multiplica")
def endpoint_multiplica(
    datos: MatricesEntrada, usuario_actual: dict = Depends(verificar_token)
):
    resultado = multiplicar(datos.matriz_a, datos.matriz_b)
    return {"resultado": resultado}


@app.get("/credenciales")
def endpoint_credenciales(usuario_actual: dict = Depends(verificar_token)):
    usuario = buscar_usuario_por_id(usuario_actual["id"])
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    return usuario