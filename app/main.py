from fastapi import FastAPI
from pydantic import BaseModel
from app.chatbot import responder

app = FastAPI(
    title="AFP AI API",
    version="1.0.0"
)


class Mensagem(BaseModel):
    usuario: str
    mensagem: str


@app.get("/")
def inicio():
    return {
        "status": "online",
        "empresa": "AFP Studio",
        "api": "AFP AI API"
    }


@app.post("/chat")
def chat(msg: Mensagem):

    resposta = responder(msg.mensagem)

    return {
        "usuario": msg.usuario,
        "pergunta": msg.mensagem,
        "resposta": resposta,
        "status": "sucesso"
    }