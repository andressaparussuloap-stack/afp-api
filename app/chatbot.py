from groq import Groq
from dotenv import load_dotenv
import os
from app.services.memoria import obter_historico

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def responder(texto: str, usuario: str):

    historico = obter_historico(usuario)

    historico.append({
        "role": "user",
        "content": texto
    })

    resposta = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=historico
    )

    mensagem = resposta.choices[0].message.content

    historico.append({
        "role": "assistant",
        "content": mensagem
    })

    return mensagem