import os
import pygame

# pasta "imagens" ao lado deste arquivo (funciona de qualquer lugar que você rode o jogo)
PASTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "imagens")


def carregar_frames(prefixo, qtd, escala=1):
    """Carrega prefixo0.png, prefixo1.png... e já devolve os frames aumentados por 'escala'.
    Chame UMA vez, depois do set_mode (convert_alpha precisa da janela criada)."""
    frames = []
    for i in range(qtd):
        img = pygame.image.load(os.path.join(PASTA, f"{prefixo}{i}.png")).convert_alpha()
        tamanho = (round(img.get_width() * escala), round(img.get_height() * escala))
        if img.get_height() > 100:
            img = pygame.transform.smoothscale(img, tamanho)    # imagem grande: suaviza
        else:
            img = pygame.transform.scale(img, tamanho)          # pixel art pequeno: mantém nítido
        frames.append(img)
    return frames


def frame_atual(frames, ms=150):
    """Qual frame mostrar agora: troca a cada 'ms' milissegundos."""
    return frames[(pygame.time.get_ticks() // ms) % len(frames)]


def imagem_inimigo(inimigo, modo):
    """Frame atual do inimigo. modo = 'mapa' ou 'batalha' (cada um tem seu tamanho)."""
    frames = getattr(inimigo, "frames_" + modo, None)
    if frames:
        return frame_atual(frames, inimigo.ms_animacao)
    return inimigo.image                                        # sem animação: usa a imagem simples
