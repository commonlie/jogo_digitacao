import random
import difflib
import unicodedata

REGEN_MANA = 5   

NOMES_ATAQUE_INIMIGO = {
    "fogo":  ["Chama Fraca"],
    "agua":  ["Jato d'Água"],
    "terra": ["Pedrada"],
}


def normalizar(texto):
    sem_acento = unicodedata.normalize("NFD", texto)
    sem_acento = "".join(c for c in sem_acento if unicodedata.category(c) != "Mn")
    return sem_acento.lower().strip()


def distancia(a, b):
    anterior = list(range(len(b) + 1))
    for i, letra_a in enumerate(a, start=1):
        atual = [i]
        for j, letra_b in enumerate(b, start=1):
            custo = 0 if letra_a == letra_b else 1
            atual.append(min(anterior[j] + 1, atual[j - 1] + 1, anterior[j - 1] + custo))
        anterior = atual
    return anterior[-1]


def procurar_habilidade(texto, habilidades, tolerancia):
    texto = normalizar(texto)
    mapa = {normalizar(nome): nome for nome in habilidades}
    if texto in mapa:
        return mapa[texto], True
    melhor_norm = min(mapa, key=lambda nome: distancia(texto, nome))
    if distancia(texto, melhor_norm) <= tolerancia:
        return mapa[melhor_norm], True
    parecidos = difflib.get_close_matches(texto, list(mapa.keys()), n=1, cutoff=0.6)
    if parecidos:
        return mapa[parecidos[0]], False
    return None, False

def usar_habilidade(texto, heroi, alvo, habilidades, tolerancia=0):
    if normalizar(texto) == "":
        return "", False                      
    nome, acertou = procurar_habilidade(texto, habilidades, tolerancia)
    if nome is None:
        return "Habilidade desconhecida! Você perdeu o turno.", True
    hab = habilidades[nome]
    if not acertou:
        perda = max(1, round(hab["custo"] / 3))
        heroi.mana = max(0, heroi.mana - perda)
        return f"Digitou errado! Perdeu {perda} de mana e o turno.", True
    if heroi.mana < hab["custo"]:
        return f"Mana insuficiente para {nome}!", False  
    if hab["tipo"] == "curar":
        mensagem = heroi.conjurar(heroi, hab["custo"], hab["mult"], "curar")
    else:
        mensagem = heroi.conjurar(alvo, hab["custo"], hab["mult"], "ataque")
    return f"Você usou {nome}! {mensagem}", True


def turno_inimigo(inimigo, heroi):
    nome = random.choice(NOMES_ATAQUE_INIMIGO[inimigo.elemento])
    resultado = inimigo.atacar(heroi)
    return f"{inimigo.nome} usou {nome}! {resultado}"

def encerrar_turno(mensagem, inimigo, heroi):
    if inimigo.esta_vivo():
        if mensagem != "":
            mensagem += "  |  "
        mensagem += turno_inimigo(inimigo, heroi)
        heroi.recuperar_mana(REGEN_MANA)
    return mensagem

def inimigo_derrotado(inimigo):
    return not inimigo.esta_vivo()