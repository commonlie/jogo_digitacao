import os
import pygame
PASTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "imagens")

def carregar_frames(prefixo, qtd, escala=1):
    frames = []
    for i in range(qtd):
        img = pygame.image.load(os.path.join(PASTA, f"{prefixo}{i}.png")).convert_alpha()
        tamanho = (round(img.get_width() * escala), round(img.get_height() * escala))
        if img.get_height() > 100:
            img = pygame.transform.smoothscale(img, tamanho)   
        else:
            img = pygame.transform.scale(img, tamanho)          
        frames.append(img)
    return frames

def frame_atual(frames, ms=150):
    return frames[(pygame.time.get_ticks() // ms) % len(frames)]


def imagem_inimigo(inimigo, modo):
    frames = getattr(inimigo, "frames_" + modo, None)
    if frames:
        return frame_atual(frames, inimigo.ms_animacao)
    return inimigo.image                                        
