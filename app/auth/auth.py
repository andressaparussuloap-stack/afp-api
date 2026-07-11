from app.auth.security import criar_token

def login(usuario:str):

	token = criar_token({
		"sub": usuario
	})

	return token

