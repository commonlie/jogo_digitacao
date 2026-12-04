def usar_habilidade(nome, vida_inimigo, mana):
    # recebe o texto digitado e a vida atual, e devolve a vida nova
    if nome.lower() == "bola de fogo" and mana >= 5:
        vida_inimigo -= 20
        mana -= 5
    return (vida_inimigo, mana)


def inimigo_derrotado(vida_inimigo):
    return vida_inimigo <= 0  # devolve True ou False