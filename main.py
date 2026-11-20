import pygame
from batalha import usar_habilidade, inimigo_derrotado
from desenho import desenhar
from inimigos import VIDA_INICIAL_INIMIGO

pygame.init()

screen = pygame.display.set_mode(size=(800, 600))     #cria a janela

text = ""                                             #guarda oque o jogador digitou ate agora

running = True                                        #"interrupitor do jogo"

fonte = pygame.font.Font(None, 60)                    #fonte criada fora do laço pois nunca muda

players_mana = 20                                     #mana do jogador
enemies_life = VIDA_INICIAL_INIMIGO

while running:

    #pega tudo que o jogador faz (digitação, clique, fechar aba) e olha um evento por vez

    for event in pygame.event.get():
        if event.type == pygame.QUIT:                #"o jogador fechou a janela?"

            running = False                          #se sim, fecha o laço

        #só eventos de teclado têm .key e .unicode, por isso essa checagem vem antes

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:

                text = text[:-1]                    #o ultimo caractere foi apagado

            #Enter = "lançar a habilidade" 

            elif event.key == pygame.K_RETURN:      
                enemies_life, players_mana = usar_habilidade(text, enemies_life, players_mana)
                text = ""
            else:
                text += event.unicode

    desenhar(screen, fonte, text, enemies_life, players_mana, inimigo_derrotado(enemies_life))

pygame.quit()