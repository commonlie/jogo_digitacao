import pygame  # cada função de desenho termina com pygame.display.flip()


def quebrar_texto(fonte, texto, largura):
    # Divide um texto comprido em várias linhas que cabem em "largura" pixels.
    # fonte.size(texto) devolve (largura, altura) que o texto ocuparia na tela.
    linhas = []
    for pedaco in texto.split("  |  "):          # cada "  |  " já começa uma linha nova
        atual = ""
        for palavra in pedaco.split(" "):
            teste = (atual + " " + palavra).strip()
            if fonte.size(teste)[0] <= largura:
                atual = teste
            else:
                linhas.append(atual)
                atual = palavra
        linhas.append(atual)
    return linhas


def desenhar_menu(screen, fonte, fonte_pequena, fundo_inicio, botao_comecar, botao_sair, mouse_pos):
    screen.blit(fundo_inicio, (0, 0))
    meio_x = screen.get_width() // 2

    titulo = fonte.render("Typegic", True, (255, 255, 255))
    screen.blit(titulo, titulo.get_rect(center=(meio_x, 200)))

    for botao, texto in [(botao_comecar, "Começar"), (botao_sair, "Sair")]:
        if botao.collidepoint(mouse_pos):
            cor_botao = (90, 80, 160)
            cor_borda_bt = (255, 255, 120)
        else:
            cor_botao = (180, 180, 220)
            cor_borda_bt = (180, 180, 220)

        pygame.draw.rect(screen, cor_botao, botao, border_radius=8)
        pygame.draw.rect(screen, cor_borda_bt, botao, 5, border_radius=8)

        texto_bt = fonte_pequena.render(texto, True, (255, 255, 255))
        screen.blit(texto_bt, texto_bt.get_rect(center=botao.center))

    pygame.display.flip()

def desenhar_classe(screen, fonte_pequena, fonte_sub, fundo_inicio, classes, habilidades, cards_classe, mouse_pos):
    screen.blit(fundo_inicio, (0, 0))

    titulo = fonte_sub.render("ESCOLHA SEU MAGO", True, (255, 255, 255))
    screen.blit(titulo, titulo.get_rect(center=(640, 75)))

    for i, classe in enumerate(classes):
        card = cards_classe[i]
        centro_x = card.centerx
        hover = card.collidepoint(mouse_pos)

        # Fundo e borda do card (acende na cor do elemento ao passar o mouse)
        cor_fundo = (45, 45, 75) if hover else (28, 28, 48)
        cor_borda = classe["cor"] if hover else (130, 130, 160)
        pygame.draw.rect(screen, cor_fundo, card, border_radius=14)
        pygame.draw.rect(screen, cor_borda, card, 3, border_radius=14)

        # Nome da classe no topo do card
        nome = fonte_sub.render(f"{i + 1} - {classe['nome']}", True, classe["cor"])
        screen.blit(nome, nome.get_rect(center=(centro_x, card.top + 45)))

        # Sprite / quadrado do mago
        quadrado = pygame.Rect(0, 0, 90, 90)
        quadrado.center = (centro_x, card.top + 130)
        pygame.draw.rect(screen, classe["cor"], quadrado, border_radius=8)

        # As 4 habilidades da classe (agora usando o y dinâmico!)
        y = card.top + 215
        for nome_hab, dados in habilidades[classe["elemento"]].items():
            texto = fonte_pequena.render(f"{nome_hab} ({dados['custo']} mana)", True, (220, 220, 220))
            screen.blit(texto, texto.get_rect(center=(centro_x, y)))
            y += 38

    ajuda = fonte_pequena.render("Clique em um mago ou aperte 1, 2 ou 3   |   ( ) = custo de mana",
                                 True, (255, 255, 120))
    screen.blit(ajuda, ajuda.get_rect(center=(640, 650)))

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


def desenhar(screen, fonte, fonte_pequena, text, inimigo, heroi, mensagem, habilidades, tempo_restante):
    # tela de BATALHA
    screen.fill((30, 30, 60))

    # herói à esquerda, inimigo à direita
    screen.blit(heroi.image, (150, 200))
    screen.blit(inimigo.image, (550, 200))

    # nome e vida de cada um em cima do seu boneco
    heroi_label = fonte_pequena.render(f"{heroi.nome}  Vida: {heroi.vida}/{heroi.vida_max}", True, (255, 255, 255))
    screen.blit(heroi_label, (150, 160))
    inimigo_label = fonte_pequena.render(f"{inimigo.nome}  Vida: {inimigo.vida}", True, (255, 255, 255))
    screen.blit(inimigo_label, inimigo_label.get_rect(topright=(795, 160)))

    nome_image = fonte.render(inimigo.nome, True, (255, 200, 80))
    screen.blit(nome_image, (5, 5))

    life_image = fonte.render(f"Vida: {inimigo.vida}", True, (255, 255, 255))
    screen.blit(life_image, (5, 50))
    mana_image = fonte.render(f"Mana: {heroi.mana}/{heroi.mana_max}", True, (80, 160, 255))
    screen.blit(mana_image, (5, 100))

    if inimigo.esta_vivo():
        # contador do turno: fica vermelho nos últimos 3 segundos
        cor_tempo = (255, 80, 80) if tempo_restante <= 3 else (255, 255, 255)
        tempo_image = fonte_pequena.render(f"Tempo: {tempo_restante}s", True, cor_tempo)
        screen.blit(tempo_image, tempo_image.get_rect(topright=(795, 8)))
    else:
        win_image = fonte.render("Inimigo derrotado!", True, (0, 255, 0))
        screen.blit(win_image, (5, 300))
        continua_image = fonte.render("ENTER para continuar", True, (255, 255, 255))
        screen.blit(continua_image, (5, 360))

    # lista de habilidades da classe (nome e custo), pra lembrar o que digitar
    screen.blit(fonte_pequena.render("Habilidades:", True, (255, 200, 80)), (480, 270))
    y = 298
    for nome_hab, dados in habilidades.items():
        linha = fonte_pequena.render(f"{nome_hab} ({dados['custo']})", True, (200, 200, 200))
        screen.blit(linha, (480, y))
        y += 26

    # o que aconteceu no último turno (quebrado em linhas pra caber na janela)
    y = 430
    for linha in quebrar_texto(fonte_pequena, mensagem, 790)[:4]:
        screen.blit(fonte_pequena.render(linha, True, (255, 255, 255)), (5, y))
        y += 26

    image = fonte.render("> " + text, True, (255, 0, 0))
    screen.blit(image, (5, 540))

    pygame.display.flip()


def desenhar_cartas(screen, fonte, fonte_pequena, cartas):
    # tela de escolha de carta: 3 cartas lado a lado
    screen.fill((25, 20, 45))

    titulo = fonte.render("ESCOLHA UMA CARTA", True, (255, 255, 120))
    screen.blit(titulo, titulo.get_rect(center=(400, 60)))

    for i, carta in enumerate(cartas):
        caixa = pygame.Rect(50 + i * 250, 140, 220, 300)
        pygame.draw.rect(screen, (50, 45, 90), caixa)                    # fundo da carta
        pygame.draw.rect(screen, (255, 255, 120), caixa, 3)              # borda

        numero = fonte.render(str(i + 1), True, (255, 255, 120))
        screen.blit(numero, numero.get_rect(center=(caixa.centerx, caixa.y + 40)))

        y = caixa.y + 90
        for linha in quebrar_texto(fonte_pequena, carta["nome"], 200):
            screen.blit(fonte_pequena.render(linha, True, (255, 255, 255)), (caixa.x + 10, y))
            y += 28
        y += 12
        for linha in quebrar_texto(fonte_pequena, carta["descricao"], 200):
            screen.blit(fonte_pequena.render(linha, True, (200, 200, 200)), (caixa.x + 10, y))
            y += 28

    ajuda = fonte_pequena.render("Aperte 1, 2 ou 3 para escolher", True, (255, 255, 255))
    screen.blit(ajuda, ajuda.get_rect(center=(400, 500)))

    pygame.display.flip()


def desenhar_fim(screen, fonte):
    screen.fill((20, 40, 20))

    titulo = fonte.render("VOCÊ VENCEU!", True, (255, 255, 80))
    screen.blit(titulo, titulo.get_rect(center=(400, 250)))

    ajuda = fonte.render("ENTER para sair", True, (255, 255, 255))
    screen.blit(ajuda, ajuda.get_rect(center=(400, 340)))

    pygame.display.flip()


def desenhar_derrota(screen, fonte):
    screen.fill((40, 15, 15))                                   # fundo vermelho bem escuro

    titulo = fonte.render("VOCÊ MORREU!", True, (255, 80, 80))  # texto em vermelho claro
    screen.blit(titulo, titulo.get_rect(center=(400, 250)))     # centralizado na janela

    ajuda = fonte.render("ENTER para sair", True, (255, 255, 255))
    screen.blit(ajuda, ajuda.get_rect(center=(400, 340)))       # logo abaixo do título

    pygame.display.flip()                                       # mostra tudo que foi desenhado