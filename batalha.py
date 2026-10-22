def usar_habilidade(nome, vida_inimigo):
    # recebe o texto digitado e a vida atual, e devolve a vida nova
    if nome.lower() == "bola de fogo":
        vida_inimigo -= 20
    return vida_inimigo


def inimigo_derrotado(vida_inimigo):
    return vida_inimigo <= 0  # devolve True ou False