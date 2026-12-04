import pygame

# Mana do jogador no começo do jogo e depois de cada vitória.
# (Provisório: quando existir o turno do inimigo e a vida do jogador, a gente ajusta.)
MANA_MAXIMA = 20


def criar_ondas():
    """
    Devolve uma lista de ONDAS. Cada onda é uma lista de inimigos.

    Cada inimigo é um dicionário com tudo que o jogo precisa saber sobre ele:
    nome, tipo (pra tabela de elementos do seu amigo), vida, cor e rect.

    O "rect" é o retângulo do inimigo no mapa: pygame.Rect(x, y, largura, altura).
    É ele que o jogador encosta pra começar a batalha.

    Por que uma FUNÇÃO e não só uma lista solta? Porque a vida dos inimigos muda
    durante o jogo. Chamando a função a gente sempre recebe inimigos "novinhos".
    """
    onda_basicos = [
        {"nome": "Goblin de Fogo",  "tipo": "fogo",  "vida": 40, "cor": (220, 70, 40),  "rect": pygame.Rect(250, 270, 50, 50)},
        {"nome": "Goblin de Água",  "tipo": "agua",  "vida": 40, "cor": (60, 120, 230), "rect": pygame.Rect(450, 100, 50, 50)},
        {"nome": "Goblin de Terra", "tipo": "terra", "vida": 40, "cor": (140, 100, 60), "rect": pygame.Rect(450, 450, 50, 50)},
    ]

    onda_mini_boss = [
        {"nome": "Mini Boss: Golem", "tipo": "terra", "vida": 60, "cor": (110, 80, 40), "rect": pygame.Rect(600, 250, 80, 80)},
    ]

    onda_boss = [
        {"nome": "Boss Final: Dragão", "tipo": "fogo", "vida": 80, "cor": (170, 20, 20), "rect": pygame.Rect(600, 230, 120, 120)},
    ]

    # a ordem da lista é a ordem do jogo: 3 inimigos -> mini boss -> boss
    return [onda_basicos, onda_mini_boss, onda_boss]