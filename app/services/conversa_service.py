from app.database.conexao import SessionLocal
from app.database.models import Conversa

def salvar_conversa(usuario, pergunta, resposta):
	db = SessionLocal()

	nova = Conversa(
		usuario=usuario,
		pergunta=pergunta,
		resposta=resposta 
	)
	db.add(nova)
	db.commit()
	db.close()

