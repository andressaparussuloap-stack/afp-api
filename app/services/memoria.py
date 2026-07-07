memorias = {}

def obter_historico(usuario: str):
    if usuario not in memorias:
        memorias[usuario] = []

    return memorias[usuario]
