from fastapi import HTTPException

def credenciais_invalidas():
    return HTTPException(status_code=400, detail="Credenciais inválidas")

def usuario_invalido():
    return HTTPException(status_code=401, detail="Usuário inválido")

def token_invalido():
    return HTTPException(status_code=401, detail="Token inválido")

def valor_invalido():
    return HTTPException(status_code=400, detail="Valor inválido")

def saldo_insuficiente():
    return HTTPException(status_code=400, detail="Saldo insuficiente")

def tipo_invalido():
    return HTTPException(status_code=400, detail="Tipo inválido")