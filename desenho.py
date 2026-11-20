import pygame  # cada função de desenho termina com pygame.display.flip()


def desenhar_menu(screen, fonte, fonte_pequena):
    screen.fill((20, 20, 40))

    titulo = fonte.render("JOGO DE DIGITAÇÃO", True, (255, 255, 255))
    # get_rect(center=...) cria um retângulo do tamanho da imagem já centralizado
    # naquele ponto. Evita ficar chutando números pra centralizar o texto.
    screen.blit(titulo, titulo.get_rect(center=(400, 220)))

    ajuda = fonte_pequena.render("Aperte ENTER para começar", True, (200, 200, 200))
    screen.blit(ajuda, ajuda.get_rect(center=(400, 320)))

    pygame.display.flip()


def desenhar_mapa(screen, fonte_pequena, jogador, inimigos):
    screen.fill((30, 70, 40))  # "chão" verde escuro

    # percorre a lista de inimigos que ainda estão vivos no mapa
    for inimigo in inimigos:
        pygame.draw.rect(screen, inimigo["cor"], inimigo["rect"])  # o corpo do inimigo
        nome = fonte_pequena.render(inimigo["nome"], True, (255, 255, 255))
        screen.blit(nome, (inimigo["rect"].x, inimigo["rect"].y - 22))  # nome em cima dele

    pygame.draw.rect(screen, (240, 220, 80), jogador)  # o jogador (quadrado amarelo)

    ajuda = fonte_pequena.render("Setas ou WASD: andar  |  Encoste num inimigo para lutar", True, (255, 255, 255))
    screen.blit(ajuda, (10, 10))

    pygame.display.flip()


def desenhar(screen, fonte, text, enemies_life, mana, enemy_defeated, nome_inimigo):
    # tela de BATALHA (a sua função de antes, com o nome do inimigo no final)
    screen.fill((30, 30, 60))

    nome_image = fonte.render(nome_inimigo, True, (255, 200, 80))
    screen.blit(nome_image, (5, 5))

    image = fonte.render(text, True, (255, 0, 0))
    screen.blit(image, (5, 500))

    if enemy_defeated:
        win_image = fonte.render("Inimigo derrotado!", True, (0, 255, 0))
        screen.blit(win_image, (5, 300))
        continua_image = fonte.render("ENTER para continuar", True, (255, 255, 255))
        screen.blit(continua_image, (5, 360))

    # max(0, ...) pra nunca aparecer vida negativa na tela
    life_image = fonte.render(f"Vida: {max(0, enemies_life)}", True, (255, 255, 255))
    screen.blit(life_image, (5, 50))
    mana_image = fonte.render(f"Mana: {mana}", True, (80, 160, 255))
    screen.blit(mana_image, (5, 100))

    pygame.display.flip()


def desenhar_fim(screen, fonte):
    screen.fill((20, 40, 20))

    titulo = fonte.render("VOCÊ VENCEU!", True, (255, 255, 80))
    screen.blit(titulo, titulo.get_rect(center=(400, 250)))

    ajuda = fonte.render("ENTER para sair", True, (255, 255, 255))
    screen.blit(ajuda, ajuda.get_rect(center=(400, 340)))

    pygame.display.flip()