from entidades import Entidades

MANA_MAXIMA = 30


def criar_ondas():
    # nome, vida, mana, ataque, defesa, elemento, crítico%, esquiva%
    onda_basicos = [
        Entidades("Goblin de Fogo",  40, 0, 10, 2, "fogo",  10, 5, pos=(250, 270)),
        Entidades("Goblin de Água",  40, 0, 10, 2, "agua",  10, 5, pos=(450, 100)),
        Entidades("Goblin de Terra", 40, 0, 10, 2, "terra", 10, 5, pos=(450, 450)),
    ]
    onda_mini_boss = [
        Entidades("Mini Boss: Golem", 60, 0, 15, 4, "terra", 10, 5, pos=(600, 250)),
    ]
    onda_boss = [
        Entidades("Boss Final: Dragão", 70, 0, 20, 2, "fogo", 15, 5, pos=(600, 230)),
    ]
    return [onda_basicos, onda_mini_boss, onda_boss]