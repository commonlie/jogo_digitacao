import random

def usar_habilidade(nome, atacante, alvo):
    if nome.lower() == "bola de fogo" and atacante.uso_mana(5):
        return atacante.atacar(alvo, elemento_ataque="fogo")
    return ""

HABILIDADES_INIMIGO = {
    "fogo":  [("Chama Fraca", "fogo")],
    "agua":  [("Jato d'Água", "agua")],
    "terra": [("Pedrada", "terra")],
}

def turno_inimigo(inimigo, heroi):
    nome, tipo = random.choice(HABILIDADES_INIMIGO[inimigo.elemento])
    resultado = inimigo.atacar(heroi, elemento_ataque=tipo)
    return f"{inimigo.nome} usou {nome}! {resultado}"

def inimigo_derrotado(inimigo):
    return not inimigo.esta_vivo()