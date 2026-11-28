import random
import difflib
import unicodedata

REGEN_MANA = 5   # mana que o herói recupera no fim de cada turno

NOMES_ATAQUE_INIMIGO = {
    "fogo":  ["Chama Fraca"],
    "agua":  ["Jato d'Água"],
    "terra": ["Pedrada"],
}


def normalizar(texto):
    # tira acento, deixa minúsculo e apaga espaços das pontas: "Bola de Fógo " -> "bola de fogo"
    sem_acento = unicodedata.normalize("NFD", texto)
    sem_acento = "".join(c for c in sem_acento if unicodedata.category(c) != "Mn")
    return sem_acento.lower().strip()


def distancia(a, b):
    # quantas letras precisam mudar (trocar, tirar ou colocar) para a virar b
    anterior = list(range(len(b) + 1))
    for i, letra_a in enumerate(a, start=1):
        atual = [i]
        for j, letra_b in enumerate(b, start=1):
            custo = 0 if letra_a == letra_b else 1
            atual.append(min(anterior[j] + 1, atual[j - 1] + 1, anterior[j - 1] + custo))
        anterior = atual
    return anterior[-1]


def procurar_habilidade(texto, habilidades, tolerancia):
    # Devolve (nome_da_habilidade, acertou):
    #   (nome, True)  -> digitou certo (ou errou dentro da tolerância da carta)
    #   (nome, False) -> errou, mas dá pra ver qual habilidade queria usar
    #   (None, False) -> não parece nenhuma habilidade
    texto = normalizar(texto)
    if texto in habilidades:
        return texto, True

    melhor = min(habilidades, key=lambda nome: distancia(texto, nome))
    if distancia(texto, melhor) <= tolerancia:
        return melhor, True

    parecidos = difflib.get_close_matches(texto, list(habilidades), n=1, cutoff=0.6)
    if parecidos:
        return parecidos[0], False
    return None, False


def usar_habilidade(texto, heroi, alvo, habilidades, tolerancia=0):
    # Devolve (mensagem, perdeu_turno).
    # heroi e alvo são objetos: o que muda neles aqui dentro já muda no jogo.
    if normalizar(texto) == "":
        return "", False                      # Enter com nada digitado: ignora

    nome, acertou = procurar_habilidade(texto, habilidades, tolerancia)

    if nome is None:
        return "Habilidade desconhecida! Você perdeu o turno.", True

    hab = habilidades[nome]

    if not acertou:
        # errou a digitação: perde 1/3 da mana da habilidade e o turno
        perda = max(1, round(hab["custo"] / 3))
        heroi.mana = max(0, heroi.mana - perda)
        return f"Digitou errado! Perdeu {perda} de mana e o turno.", True

    if heroi.mana < hab["custo"]:
        return f"Mana insuficiente para {nome}!", False   # não perde o turno

    # conjurar (do Entidades) gasta a mana e faz o ataque ou a cura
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
    # Chamado quando o herói gastou ou perdeu o turno: o inimigo (se vivo) contra-ataca
    # e o herói recupera um pouco de mana. Devolve a mensagem com o texto do inimigo.
    if inimigo.esta_vivo():
        if mensagem != "":
            mensagem += "  |  "
        mensagem += turno_inimigo(inimigo, heroi)
        heroi.recuperar_mana(REGEN_MANA)
    return mensagem


def inimigo_derrotado(inimigo):
    return not inimigo.esta_vivo()
