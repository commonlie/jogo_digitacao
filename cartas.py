import random

# Cada carta é um dicionário com um "id" (usado em aplicar_carta), o nome e a descrição
# que aparecem na tela. Para criar uma carta nova: adicione aqui e um "elif" em aplicar_carta.
CARTAS = [
    {"id": "vida",       "nome": "Coração de Ferro",  "descricao": "+20 de vida máxima e cura 20"},
    {"id": "mana",       "nome": "Fonte de Mana",     "descricao": "+10 de mana máxima"},
    {"id": "forca",      "nome": "Força Bruta",       "descricao": "+5 de ataque"},
    {"id": "tolerancia", "nome": "Dedos Ágeis",       "descricao": "Aceita +1 letra errada ao digitar"},
    {"id": "defesa",     "nome": "Pele de Pedra",     "descricao": "+2 de defesa"},
    {"id": "esquiva",    "nome": "Reflexos",          "descricao": "+5% de esquiva"},
    {"id": "critico",    "nome": "Olho Clínico",      "descricao": "+5% de chance de crítico"},
    {"id": "tempo",      "nome": "Relógio de Areia",  "descricao": "+3 segundos por turno"},
]


def sortear_cartas(quantidade=3):
    # random.sample escolhe SEM repetir, então as 3 cartas da tela são sempre diferentes
    return random.sample(CARTAS, quantidade)


def aplicar_carta(carta, heroi, bonus):
    # heroi é o objeto Entidades (vida, mana, ataque...). bonus é um dicionário simples
    # com o que não existe no Entidades: {"tolerancia": letras erradas aceitas, "tempo": segundos}
    c = carta["id"]
    if c == "vida":
        heroi.vida_max += 20
        heroi.curar(20)
    elif c == "mana":
        heroi.mana_max += 10
        heroi.mana += 10
    elif c == "forca":
        heroi.ataque += 5
    elif c == "tolerancia":
        bonus["tolerancia"] += 1
    elif c == "defesa":
        heroi.defesa += 2
    elif c == "esquiva":
        heroi.esquiva += 5
    elif c == "critico":
        heroi.critico += 5
    elif c == "tempo":
        bonus["tempo"] += 3
