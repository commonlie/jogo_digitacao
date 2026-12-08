import pygame
from entidades import Entidades
from animacao import carregar_frames

# Mana do jogador no começo do jogo e depois de cada vitória.
MANA_MAXIMA = 30


def _criar_inimigo(nome, vida, mana, ataque, defesa, elemento, critico, esquiva,
                   sprite, centro, escala_mapa, escala_batalha, ms=150):
    """Cria um Entidades com animação. 'sprite' é o começo do nome dos 4 arquivos (ex.: goblin_fogo_).
    escala_mapa / escala_batalha: quantas vezes o desenho é aumentado em cada tela."""
    inimigo = Entidades(
        nome=nome,
        vida=vida,
        mana=mana,
        ataque=ataque,
        defesa=defesa,
        elemento=elemento,
        critico=critico,
        esquiva=esquiva,
    )
    inimigo.frames_mapa = carregar_frames(sprite, 4, escala_mapa)
    inimigo.frames_batalha = carregar_frames(sprite, 4, escala_batalha)
    inimigo.ms_animacao = ms
    inimigo.image = inimigo.frames_mapa[0]
    inimigo.rect = inimigo.image.get_rect(center=centro)    # a caixa de colisão tem o tamanho do desenho
    return inimigo


def criar_ondas():
    """
    Devolve uma lista de ONDAS. Cada onda é uma lista de objetos Entidades.
    """
    onda_basicos = [
        _criar_inimigo("Goblin de Fogo",  40, 20, 12, 2, "fogo",  5, 5, "goblin_fogo_",  (275, 295), 5, 8),
        _criar_inimigo("Goblin de Água",  40, 20, 12, 2, "agua",  5, 5, "goblin_agua_",  (475, 125), 5, 8),
        _criar_inimigo("Goblin de Terra", 40, 20, 12, 2, "terra", 5, 5, "goblin_terra_", (475, 475), 5, 8),
    ]

    onda_mini_boss = [
        _criar_inimigo("Mini Boss: Orc", 60, 30, 16, 4, "terra", 10, 5, "ogre_", (640, 290), 6, 7, ms=220),
    ]

    onda_boss = [
        # o demônio já é grande (330 px de altura): escala 0.6 no mapa, 1 na batalha
        _criar_inimigo("Boss Final: Demônio", 80, 40, 20, 5, "fogo", 15, 10, "boss_", (660, 300), 0.7, 1, ms=250),
    ]

    return [onda_basicos, onda_mini_boss, onda_boss]
