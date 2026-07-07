from app.database.conexao import engine
from app.database.models import Base


Base.metadata.create_all(bind=engine)

print("Tabelas criadas com sucesso!")
