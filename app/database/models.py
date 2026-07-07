from sqlalchemy import Column, Integer, String, Text
from app.database.conexao import Base


class Conversa(Base):

    __tablename__ = "conversas"

    id = Column(Integer, primary_key=True, index=True)

    usuario = Column(String)

    pergunta = Column(Text)

    resposta = Column(Text)
