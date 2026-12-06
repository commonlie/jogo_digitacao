import pygame  # cada função de desenho termina com pygame.display.flip()
from animacao import imagem_inimigo, frame_atual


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


def desenhar_menu(screen, fonte, fonte_pequena):
    screen.fill((20, 20, 40))

    titulo = fonte.render("JOGO DE DIGITAÇÃO", True, (255, 255, 255))
    # get_rect(center=...) cria um retângulo do tamanho da imagem já centralizado
    # naquele ponto. Evita ficar chutando números pra centralizar o texto.
    screen.blit(titulo, titulo.get_rect(center=(400, 220)))

    ajuda = fonte_pequena.render("Aperte ENTER para começar", True, (200, 200, 200))
    screen.blit(ajuda, ajuda.get_rect(center=(400, 320)))

    pygame.display.flip()


def desenhar_classe(screen, fonte, fonte_pequena, classes, habilidades, frames_classes):
    # Tela de escolha de classe: três colunas, uma por elemento, com as 4 habilidades de cada.
    screen.fill((20, 20, 40))

    titulo = fonte.render("ESCOLHA SUA CLASSE", True, (255, 255, 255))
    screen.blit(titulo, titulo.get_rect(center=(400, 50)))

    for i, classe in enumerate(classes):
        centro_x = 140 + i * 260                                   # 140, 400, 660

        img_mago = frame_atual(frames_classes[i])                  # o mago da classe, parado (animação rodando)
        screen.blit(img_mago, img_mago.get_rect(midbottom=(centro_x, 190)))

        nome = fonte_pequena.render(f"{i + 1} - {classe['nome']}", True, (255, 255, 255))
        screen.blit(nome, nome.get_rect(center=(centro_x, 205)))

        # as 4 habilidades da classe, lidas da tabela habilidades.py
        y = 250
        for nome_hab, dados in habilidades[classe["elemento"]].items():
            texto = fonte_pequena.render(f"{nome_hab} ({dados['custo']})", True, (200, 200, 200))
            screen.blit(texto, texto.get_rect(center=(centro_x, y)))
            y += 32

    ajuda = fonte_pequena.render("Aperte 1, 2 ou 3   |   o número entre parênteses é o custo de mana",
                                 True, (255, 255, 120))
    screen.blit(ajuda, ajuda.get_rect(center=(400, 520)))

    pygame.display.flip()


def desenhar_mapa(screen, fonte_pequena, jogador, inimigos, img_heroi):
    screen.fill((30, 70, 40))  # "chão" verde escuro

    # percorre a lista de inimigos que ainda estão vivos no mapa
    for inimigo in inimigos:
        img_mapa = pygame.transform.flip(imagem_inimigo(inimigo, "mapa"), True, False)   # frame atual, espelhado
        screen.blit(img_mapa, inimigo.rect)
        nome = fonte_pequena.render(inimigo.nome, True, (255, 255, 255))
        screen.blit(nome, nome.get_rect(midbottom=(inimigo.rect.centerx, inimigo.rect.y - 4)))

    # o herói: os pés ficam na base do retângulo "jogador" (que continua sendo a caixa de colisão)
    screen.blit(img_heroi, img_heroi.get_rect(midbottom=jogador.midbottom))

    ajuda = fonte_pequena.render("Setas ou WASD: andar  |  Encoste num inimigo para lutar", True, (255, 255, 255))
    screen.blit(ajuda, (10, 10))

    pygame.display.flip()


def desenhar(screen, fonte, fonte_pequena, text, inimigo, heroi, mensagem, habilidades, tempo_restante, img_heroi):
    # tela de BATALHA
    screen.fill((30, 30, 60))

    # herói à esquerda, inimigo à direita (os dois "em pé" na mesma linha do chão)
    chao = 420
    largura = screen.get_width()
    heroi_rect = img_heroi.get_rect(midbottom=(230, chao))
    screen.blit(img_heroi, heroi_rect)

    # nome e vida de cada um em cima do seu boneco
    heroi_label = fonte_pequena.render(f"{heroi.nome}  Vida: {heroi.vida}/{heroi.vida_max}", True, (255, 255, 255))
    mana_label = fonte_pequena.render(f"Mana: {heroi.mana}/{heroi.mana_max}", True, (80, 160, 255))
    screen.blit(mana_label, mana_label.get_rect(midbottom=(heroi_rect.centerx, heroi_rect.y - 8)))
    screen.blit(heroi_label, heroi_label.get_rect(midbottom=(heroi_rect.centerx, heroi_rect.y - 8 - 26)))

    if inimigo.esta_vivo():                                  # inimigo derrotado some da tela
        img_inimigo = imagem_inimigo(inimigo, "batalha")
        img_inimigo = pygame.transform.flip(img_inimigo, True, False)   # espelha: o inimigo olha pro herói
        inimigo_rect = img_inimigo.get_rect(midbottom=(largura - 230, chao))
        screen.blit(img_inimigo, inimigo_rect)
        inimigo_label = fonte_pequena.render(f"{inimigo.nome}  Vida: {inimigo.vida}", True, (255, 255, 255))
        screen.blit(inimigo_label, inimigo_label.get_rect(midbottom=(inimigo_rect.centerx, inimigo_rect.y - 8)))

    nome_image = fonte.render(inimigo.nome, True, (255, 200, 80))
    screen.blit(nome_image, (5, 5))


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