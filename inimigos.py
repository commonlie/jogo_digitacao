import pygame
from entidades import Entidades

# Mana do jogador no começo do jogo e depois de cada vitória.
MANA_MAXIMA = 20


def _criar_inimigo(nome, vida, mana, ataque, defesa, elemento, critico, esquiva, cor, rect):
    """Cria uma instância de Entidades com tamanho, posição e cor definidos."""
    inimigo = Entidades(
        nome=nome,
        vida=vida,
        mana=mana,
        ataque=ataque,
        defesa=defesa,
        elemento=elemento,
        critico=critico,
        esquiva=esquiva,
        pos=(rect.x, rect.y)
    )
    inimigo.image = pygame.Surface((rect.width, rect.height))
    inimigo.image.fill(cor)
    inimigo.rect = rect
    return inimigo


def criar_ondas():
    """
    Devolve uma lista de ONDAS. Cada onda é uma lista de objetos Entidades.
    """
    onda_basicos = [
        _criar_inimigo("Goblin de Fogo",  40, 20, 12, 2, "fogo",  5, 5, (220, 70, 40),  pygame.Rect(250, 270, 50, 50)),
        _criar_inimigo("Goblin de Água",  40, 20, 12, 2, "agua",  5, 5, (60, 120, 230), pygame.Rect(450, 100, 50, 50)),
        _criar_inimigo("Goblin de Terra", 40, 20, 12, 2, "terra", 5, 5, (140, 100, 60), pygame.Rect(450, 450, 50, 50)),
    ]

    onda_mini_boss = [
        _criar_inimigo("Mini Boss: Golem", 60, 30, 16, 4, "terra", 10, 5, (110, 80, 40), pygame.Rect(600, 250, 80, 80)),
    ]

    onda_boss = [
        _criar_inimigo("Boss Final: Dragão", 80, 40, 20, 5, "fogo", 15, 10, (170, 20, 20), pygame.Rect(600, 230, 120, 120)),
    ]

    return [onda_basicos, onda_mini_boss, onda_boss]