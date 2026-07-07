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
        "empresa": "AFP Studio"
    }


@app.post("/chat")
def chat(msg: Mensagem):

    resposta = responder(
        msg.usuario,
        msg.mensagem
    )

    return {
        "usuario": msg.usuario,
        "pergunta": msg.mensagem,
        "resposta": resposta
    }
