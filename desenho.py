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
        screen.blit(inimigo.image, inimigo.rect)
        nome = fonte_pequena.render(inimigo.nome, True, (255, 255, 255))
        screen.blit(nome, (inimigo.rect.x, inimigo.rect.y - 22))

    pygame.draw.rect(screen, (240, 220, 80), jogador)  # o jogador (quadrado amarelo)

    ajuda = fonte_pequena.render("Setas ou WASD: andar  |  Encoste num inimigo para lutar", True, (255, 255, 255))
    screen.blit(ajuda, (10, 10))

    pygame.display.flip()


def desenhar(screen, fonte, fonte_pequena, text, inimigo, heroi, mensagem):
    # tela de BATALHA (a sua função de antes, com o nome do inimigo no final)
    screen.fill((30, 30, 60))

    # herói à esquerda, inimigo à direita
    screen.blit(heroi.image, (150, 200))
    screen.blit(inimigo.image, (550, 200))

    # nome e vida de cada um embaixo do seu boneco
    screen.blit(fonte_pequena.render(f"{heroi.nome}  Vida: {heroi.vida}", True, (255,255,255)), (150, 160))
    screen.blit(fonte_pequena.render(f"{inimigo.nome}  Vida: {inimigo.vida}", True, (255,255,255)), (550, 160))

    nome_image = fonte.render(inimigo.nome, True, (255, 200, 80))
    screen.blit(nome_image, (5, 5))

    image = fonte.render(text, True, (255, 0, 0))
    screen.blit(image, (5, 500))

    if not inimigo.esta_vivo():
        win_image = fonte.render("Inimigo derrotado!", True, (0, 255, 0))
        screen.blit(win_image, (5, 300))
        continua_image = fonte.render("ENTER para continuar", True, (255, 255, 255))
        screen.blit(continua_image, (5, 360))

    # max(0, ...) pra nunca aparecer vida negativa na tela
    life_image = fonte.render(f"Vida: {inimigo.vida}", True, (255, 255, 255))
    screen.blit(life_image, (5, 50))
    mana_image = fonte.render(f"Mana: {heroi.mana}", True, (80, 160, 255))
    screen.blit(mana_image, (5, 100))

    screen.blit(fonte_pequena.render(mensagem, True, (255, 255, 255)), (5, 450))

    pygame.display.flip()


def desenhar_fim(screen, fonte):
    screen.fill((20, 40, 20))

    titulo = fonte.render("VOCÊ VENCEU!", True, (255, 255, 80))
    screen.blit(titulo, titulo.get_rect(center=(400, 250)))

    ajuda = fonte.render("ENTER para sair", True, (255, 255, 255))
    screen.blit(ajuda, ajuda.get_rect(center=(400, 340)))

    pygame.display.flip()