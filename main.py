from fastapi import FastAPI, Depends
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel

from database import users_db, accounts
from security import create_token, get_current_user
from exceptions import (
    credenciais_invalidas,
    valor_invalido,
    saldo_insuficiente,
    tipo_invalido
)

app = FastAPI()

class Transacao(BaseModel):
    tipo: str
    valor: float

class Token(BaseModel):
    access_token: str
    token_type: str


@app.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = users_db.get(form_data.username)

    if not user or user["password"] != form_data.password:
        raise credenciais_invalidas()

    token = create_token({"sub": user["username"]})
    return {"access_token": token, "token_type": "bearer"}


@app.post("/transacoes")
async def criar_transacao(
    transacao: Transacao,
    user: str = Depends(get_current_user)
):
    conta = accounts[user]

    if transacao.valor <= 0:
        raise valor_invalido()

    if transacao.tipo == "deposito":
        conta["saldo"] += transacao.valor

    elif transacao.tipo == "saque":
        if conta["saldo"] < transacao.valor:
            raise saldo_insuficiente()
        conta["saldo"] -= transacao.valor

    else:
        raise tipo_invalido()

    conta["transacoes"].append(transacao.dict())

    return {
        "mensagem": "Transação realizada com sucesso",
        "saldo": conta["saldo"]
    }


@app.get("/extrato")
async def extrato(user: str = Depends(get_current_user)):
    conta = accounts[user]

    return {
        "saldo": conta["saldo"],
        "transacoes": conta["transacoes"]
    }