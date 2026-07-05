from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="AFP AI API",
    description="API de Inteligência Artificial da AFP Studio",
    version="1.0.0"
)

class Mensagem(BaseModel):
    mensagem: str

@app.get("/")
def inicio():
    return {
        "status": "online",
        "empresa": "AFP Studio"
    }

@app.post("/chat")
def chat(mensagem: Mensagem):
    return {
        "pergunta": mensagem.mensagem,
        "resposta": f"Olá! Você disse: {mensagem.mensagem}"
    }
    