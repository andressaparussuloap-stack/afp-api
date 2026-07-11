from datetime import datetime, timedelta

from jose import jwt

SECRET_KEY = "troque-esta-chave-por-uma-chave-bem-grande"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


def criar_token(dados: dict) -> str:
    dados = dados.copy()

    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    dados.update({"exp": expire})

    return jwt.encode(dados, SECRET_KEY, algorithm=ALGORITHM)

