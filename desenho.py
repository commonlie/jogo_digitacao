import random  # pro tremor do inimigo quando leva dano
import pygame  # cada função de desenho termina com pygame.display.flip()
from animacao import imagem_inimigo, frame_atual
from habilidades import CLASSES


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


def desenhar_menu(screen, fonte, fonte_pequena, fonte_botao, fundo_inicio, botao_comecar, botao_sair, mouse_pos):
    screen.blit(fundo_inicio, (0, 0))

    logo_jogo = pygame.image.load("imagens/logo_jogo.png").convert_alpha()
    logo_jogo_reduzida = pygame.transform.scale_by(logo_jogo, 0.1)
    screen.blit(logo_jogo_reduzida, (510, 100))

    for botao, texto in [(botao_comecar, "Começar"), (botao_sair, "Sair")]:
        if botao.collidepoint(mouse_pos):
            cor_botao = (198, 114, 34)
            cor_borda_bt = (255, 204, 102)
        else:
            cor_botao = (235, 152, 52)
            cor_borda_bt = (255, 204, 102)

        pygame.draw.rect(screen, cor_botao, botao, border_radius=5)
        pygame.draw.rect(screen, cor_borda_bt, botao, 2, border_radius=5)

        texto_bt = fonte_botao.render(texto, True, (35, 20, 10))
        screen.blit(texto_bt, texto_bt.get_rect(center=botao.center))

    pygame.display.flip()

def desenhar_classe(screen, fonte_pequena, fonte_sub, fundo_inicio, classes, habilidades, cards_classe, mouse_pos, frames_classes):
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

        # O mago da classe, parado (com a animação rodando)
        img_mago = frame_atual(frames_classes[i])
        screen.blit(img_mago, img_mago.get_rect(midbottom=(centro_x, card.top + 185)))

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


def desenhar_mapa(screen, fonte_pequena, jogador, inimigos, img_heroi, fundo_monstros):
    screen.blit(fundo_monstros, (0, 0))  # "chão" verde escuro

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


def desenhar_texto(screen, fonte, texto, cor, largura_max=None, **posicao):
    # Escreve um texto com sombra preta (pra dar pra ler em cima do fundo).
    # largura_max: se o texto for mais largo que isso, ele é encolhido pra caber.
    # **posicao: onde colocar, ex.: topleft=(10, 10) ou midbottom=(300, 200)
    img = fonte.render(texto, True, cor)
    sombra = fonte.render(texto, True, (0, 0, 0))
    if largura_max and img.get_width() > largura_max:
        tamanho = (largura_max, round(img.get_height() * largura_max / img.get_width()))
        img = pygame.transform.smoothscale(img, tamanho)
        sombra = pygame.transform.smoothscale(sombra, tamanho)
    rect = img.get_rect(**posicao)
    screen.blit(sombra, rect.move(2, 2))
    screen.blit(img, rect)
    return rect


def sombra_no_chao(screen, rect, chao):
    # uma elipse escura embaixo dos pés: dá a sensação de que o personagem está apoiado no chão
    sombra = pygame.Surface((int(rect.width * 0.8), 26), pygame.SRCALPHA)
    pygame.draw.ellipse(sombra, (0, 0, 0, 110), sombra.get_rect())
    screen.blit(sombra, sombra.get_rect(center=(rect.centerx, chao - 4)))


def desenhar(screen, fonte, fonte_pequena, text, inimigo, heroi, mensagem, habilidades, tempo_restante, img_heroi, fundo, inimigo_machucado=False):
    # tela de BATALHA
    screen.blit(fundo, (0, 0))                              # o cenário

    # herói à esquerda, inimigo à direita, com os pés no piso de pedra do cenário
    chao = 670                                              # y dos pés (meio do piso)
    largura = screen.get_width()
    heroi_rect = img_heroi.get_rect(midbottom=(230, chao))
    sombra_no_chao(screen, heroi_rect, chao)
    screen.blit(img_heroi, heroi_rect)

    # nome e vida de cada um em cima do seu boneco
    desenhar_texto(screen, fonte_pequena, f"Mana: {heroi.mana}/{heroi.mana_max}", (80, 170, 255),
                   midbottom=(heroi_rect.centerx, heroi_rect.y - 8))
    desenhar_texto(screen, fonte_pequena, f"{heroi.nome}  Vida: {heroi.vida}/{heroi.vida_max}", (255, 255, 255),
                   midbottom=(heroi_rect.centerx, heroi_rect.y - 8 - 26))

    if inimigo.esta_vivo():                                  # inimigo derrotado some da tela
        img_inimigo = imagem_inimigo(inimigo, "batalha")
        img_inimigo = pygame.transform.flip(img_inimigo, True, False)   # espelha: o inimigo olha pro herói
        tremida = 0
        if inimigo_machucado:
            # levou dano agora: pinta uma cópia de vermelho e balança alguns pixels pros lados
            img_inimigo = img_inimigo.copy()                 # copia, senão o frame original ficaria vermelho pra sempre
            # BLEND_RGB_ADD soma essa cor nos pixels visíveis e não mexe na transparência
            img_inimigo.fill((150, 30, 30, 0), special_flags=pygame.BLEND_RGB_ADD)
            tremida = random.randint(-6, 6)                  # deslocamento horizontal aleatório
        inimigo_rect = img_inimigo.get_rect(midbottom=(largura - 230 + tremida, chao))
        sombra_no_chao(screen, inimigo_rect, chao)
        screen.blit(img_inimigo, inimigo_rect)
        desenhar_texto(screen, fonte_pequena, f"{inimigo.nome}  Vida: {inimigo.vida}", (255, 255, 255),
                       midbottom=(inimigo_rect.centerx, inimigo_rect.y - 8))

    cor_nome = next(c["cor"] for c in CLASSES if c["elemento"] == heroi.elemento)   # cor do mago escolhido
    desenhar_texto(screen, fonte, inimigo.nome, cor_nome, midtop=(largura // 2, 5))  # centralizado no topo

    if inimigo.esta_vivo():
        # contador do turno: fica vermelho nos últimos 3 segundos
        cor_tempo = (255, 80, 80) if tempo_restante <= 3 else (255, 255, 255)
        desenhar_texto(screen, fonte_pequena, f"Tempo: {tempo_restante}s", cor_tempo, topright=(largura - 15, 12))

    # painel escuro no meio da tela (entre os dois personagens) onde ficam os textos
    painel = pygame.Surface((540, 375), pygame.SRCALPHA)
    painel.fill((0, 0, 0, 130))
    screen.blit(painel, (350, 230))
    x = 370                                                  # começo dos textos dentro do painel

    if inimigo.esta_vivo():
        # lista de habilidades da classe (nome e custo), pra lembrar o que digitar
        desenhar_texto(screen, fonte_pequena, "Habilidades:", (255, 200, 80), topleft=(x, 245))
        y = 275
        for nome_hab, dados in habilidades.items():
            desenhar_texto(screen, fonte_pequena, f"{nome_hab} ({dados['custo']})", (210, 210, 210), topleft=(x, y))
            y += 26
    else:
        desenhar_texto(screen, fonte, "Inimigo derrotado!", (0, 255, 0), largura_max=500, center=(620, 295))
        desenhar_texto(screen, fonte_pequena, "ENTER para continuar", (255, 255, 255), center=(620, 360))

    # o que aconteceu no último turno (quebrado em linhas pra caber no painel)
    y = 390
    for linha in quebrar_texto(fonte_pequena, mensagem, 500)[:4]:
        desenhar_texto(screen, fonte_pequena, linha, (255, 255, 255), topleft=(x, y))
        y += 26

    # o que o jogador está digitando (encolhe se ficar comprido)
    desenhar_texto(screen, fonte, "> " + text, (255, 90, 90), largura_max=500, topleft=(x, 515))

    pygame.display.flip()


def desenhar_cartas(screen, fonte, fonte_pequena, cartas):
    # tela de escolha de carta: 3 cartas lado a lado
    largura = screen.get_width()
    screen.fill((25, 20, 45))

    titulo = fonte.render("ESCOLHA UMA CARTA", True, (255, 255, 120))
    screen.blit(titulo, titulo.get_rect(center=(largura // 2, 100)))
    larg_carta = 220                                  # largura de cada carta (a mesma do Rect)
    espaco = 30                                       # espaço entre cartas
    total = 3 * larg_carta + 2 * espaco               # 3 cartas + 2 espaços = 720
    inicio_x = (largura - total) // 2                 # sobra dividida pros dois lados = 280

    for i, carta in enumerate(cartas):
        caixa = pygame.Rect(inicio_x + i * (larg_carta + espaco), 210, larg_carta, 300)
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
    screen.blit(ajuda, ajuda.get_rect(center=(largura // 2, 570)))

    pygame.display.flip()


def desenhar_fim(screen, fonte_fim, gif_vitoria, indice_frame, ultimo_tempo):
    agora = pygame.time.get_ticks()
    if agora - ultimo_tempo > 80:
        indice_frame = (indice_frame + 1) % len(gif_vitoria)
        ultimo_tempo = agora

    screen.blit(gif_vitoria[indice_frame], (0, 0))

    titulo = fonte_fim.render("VOCÊ VENCEU!", True, (255, 255, 80))
    screen.blit(titulo, titulo.get_rect(center=(1280//2, 720//2 - 100)))

    ajuda = fonte_fim.render("ENTER para sair", True, (255, 255, 255))
    screen.blit(ajuda, ajuda.get_rect(center=(1280//2, 720//2)))

    pygame.display.flip()
    return indice_frame, ultimo_tempo 


def desenhar_derrota(screen, fonte_fim, gif_derrota, indice_frame, ultimo_tempo):
    agora = pygame.time.get_ticks()
    if agora - ultimo_tempo > 80:  # Troca o frame a cada 80ms (~12 FPS)
        indice_frame = (indice_frame + 1) % len(gif_derrota)
        ultimo_tempo = agora

    screen.blit(gif_derrota[indice_frame], (0, 0))                                 

    titulo = fonte_fim.render("VOCÊ MORREU!", True, (255, 80, 80))  # texto em vermelho claro
    screen.blit(titulo, titulo.get_rect(center=(1280//2, 720//2 - 100)))     # centralizado na janela

    ajuda = fonte_fim.render("ENTER para sair", True, (255, 255, 255))
    screen.blit(ajuda, ajuda.get_rect(center=(1280//2, 720//2)))       # logo abaixo do título

    pygame.display.flip()                                    
    return indice_frame, ultimo_tempo 