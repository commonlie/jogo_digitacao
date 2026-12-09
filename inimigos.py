import pygame
from entidades import Entidades
from animacao import carregar_frames
MANA_MAXIMA = 30


def _criar_inimigo(nome, vida, mana, ataque, defesa, elemento, critico, esquiva,
                   sprite, centro, escala_mapa, escala_batalha, ms=150):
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
    inimigo.rect = inimigo.image.get_rect(center=centro)  
    return inimigo


def criar_ondas():
    onda_basicos = [
        _criar_inimigo("Goblin de Fogo",  40, 20, 12, 2, "fogo",  5, 5, "goblin_fogo_",  (800, 350), 5, 8),
        _criar_inimigo("Goblin de Água",  40, 20, 12, 2, "agua",  5, 5, "goblin_agua_",  (950, 250), 5, 8),
        _criar_inimigo("Goblin de Terra", 40, 20, 12, 2, "terra", 5, 5, "goblin_terra_", (950, 450), 5, 8),
    ]

    onda_mini_boss = [
        _criar_inimigo("Mini Boss: Orc", 60, 30, 16, 4, "terra", 10, 5, "ogre_", (1050, 350), 6, 7, ms=220),
    ]

    onda_boss = [
        _criar_inimigo("Boss Final: Demônio", 80, 40, 20, 5, "fogo", 15, 10, "boss_", (1100, 350), 0.7, 1, ms=250),
    ]

    return [onda_basicos, onda_mini_boss, onda_boss]
