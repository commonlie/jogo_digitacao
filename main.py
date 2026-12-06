import math
import pygame
from batalha import usar_habilidade, encerrar_turno, inimigo_derrotado
from desenho import (desenhar_menu, desenhar_classe, desenhar_mapa, desenhar,
                     desenhar_cartas, desenhar_fim, desenhar_derrota)
from habilidades import HABILIDADES, CLASSES
from inimigos import criar_ondas, MANA_MAXIMA
from entidades import Entidades
from cartas import sortear_cartas, aplicar_carta

pygame.init()

clock = pygame.time.Clock()
screen = pygame.display.set_mode(size=(1280, 720 ))

img_jogo = pygame.image.load("imagens/fundo_jogo.jpg").convert()
fundo_mapa = pygame.transform.scale(img_jogo, (1280, 720))

fundo_desfocado = pygame.transform.smoothscale(
    pygame.transform.smoothscale(fundo_mapa, (160, 90)),
    (1280, 720)
) 

fundo_inicio = fundo_desfocado.copy()
tela_escura = pygame.Surface((1280, 720), pygame.SRCALPHA)
tela_escura.fill((0, 0, 0, 140))
fundo_inicio.blit(tela_escura, (0, 0))

botao_comecar = pygame.Rect(0, 0, 350, 90)
botao_comecar.center = (640, 300)
botao_sair = pygame.Rect(0, 0, 350, 90)
botao_sair.center = (640, 440)


fonte = pygame.font.SysFont("snapitc", 72)
fonte_sub = pygame.font.SysFont("swiss721extended", 34)                      # fontes criadas UMA vez, fora do laço
fonte_pequena = pygame.font.SysFont("tempussansitc", 22)

VELOCIDADE = 5                                        # pixels que o jogador anda por quadro
POSICAO_INICIAL = (50, 275)                           # onde o jogador nasce no mapa
TEMPO_TURNO = 10                                      # segundos que o jogador tem pra agir em cada turno

# ---------- ESTADO DO JOGO (tudo que muda durante a partida) ----------
# telas: "menu", "classe", "mapa", "batalha", "cartas", "fim" e "derrota"
tela = "menu"                       # em qual tela estamos
running = True                      # "interruptor" do jogo
text = ""                           # o que o jogador digitou até agora (na batalha)
mensagem = ""                       # o que aconteceu no último turno

heroi = None                        # o herói só é criado depois que o jogador escolhe a classe
habilidades_heroi = {}              # as 4 habilidades da classe escolhida (vem de habilidades.py)
bonus = {"tolerancia": 0, "tempo": TEMPO_TURNO}   # coisas que as cartas mudam e não existem no Entidades
cartas_oferecidas = []              # as 3 cartas que aparecem na tela de cartas
inicio_turno = 0                    # momento (em milissegundos) em que o turno atual começou

jogador = pygame.Rect(POSICAO_INICIAL[0], POSICAO_INICIAL[1], 40, 40)   # retângulo do jogador no mapa

ondas = criar_ondas()               # [onda dos 3 inimigos, onda do mini boss, onda do boss]
onda_atual = 0                      # em qual onda estamos (0, 1 ou 2)
inimigos = ondas[onda_atual]        # inimigos que estão no mapa AGORA
inimigo_atual = None                # o inimigo que o jogador está enfrentando na batalha

classe_magos = []
for i in range(3):
    card = pygame.Rect(0, 0, 330, 440)
    card.center = (260 + i * 380, 365)  # 260, 640, 1020
    classe_magos.append(card)

# ---------- LAÇO PRINCIPAL ----------
while running:

    # ===== 1) EVENTOS: o que o jogador fez? =====
    for event in pygame.event.get():
        if event.type == pygame.QUIT:                 # fechar a janela funciona em QUALQUER tela
            running = False

        if event.type == pygame.KEYDOWN:              # uma tecla foi apertada

            if tela == "menu":
                if event.key == pygame.K_RETURN:
                    tela = "classe"

            elif tela == "classe":
                # teclas 1, 2 e 3 escolhem a classe (fogo, água, terra)
                if event.key in (pygame.K_1, pygame.K_2, pygame.K_3):
                    elemento = CLASSES[event.key - pygame.K_1]["elemento"]
                    # nome, vida, mana, ataque, defesa, elemento, crítico%, esquiva%
                    heroi = Entidades("Herói", 100, MANA_MAXIMA, 20, 3, elemento, 15, 10, pos=POSICAO_INICIAL)
                    habilidades_heroi = HABILIDADES[elemento]
                    tela = "mapa"

            # na tela "mapa" não tem nada aqui: andar é tratado mais abaixo (teclas seguradas)

            elif tela == "batalha":
                if inimigo_derrotado(inimigo_atual):
                    # inimigo morreu: o único botão que vale é ENTER, pra voltar ao mapa
                    if event.key == pygame.K_RETURN:
                        inimigos.remove(inimigo_atual)    # tira o inimigo derrotado do mapa
                        heroi.mana = heroi.mana_max       # (provisório) recupera a mana
                        heroi.curar(25)                   # e um pouco de vida, pra aguentar as próximas lutas
                        tela = "mapa"

                        # se não sobrou ninguém no mapa, vem a próxima onda
                        if len(inimigos) == 0:
                            onda_atual += 1
                            if onda_atual < len(ondas):
                                inimigos = ondas[onda_atual]
                                jogador.topleft = POSICAO_INICIAL   # volta o jogador pro começo
                                cartas_oferecidas = sortear_cartas(3)
                                tela = "cartas"                     # antes da próxima onda, escolhe uma carta
                            else:
                                tela = "fim"                        # acabaram as ondas: ganhou!

                elif event.key == pygame.K_BACKSPACE:
                    text = text[:-1]                  # apaga a última letra
                elif event.key == pygame.K_RETURN:
                    # Enter = "lançar a habilidade". Devolve a mensagem e se o turno foi gasto.
                    mensagem, perdeu_turno = usar_habilidade(text, heroi, inimigo_atual,
                                                             habilidades_heroi, bonus["tolerancia"])
                    if perdeu_turno:
                        mensagem = encerrar_turno(mensagem, inimigo_atual, heroi)   # o inimigo contra-ataca
                        inicio_turno = pygame.time.get_ticks()                      # novo turno, relógio zera
                        if not heroi.esta_vivo():
                            tela = "derrota"
                    text = ""
                elif event.unicode.isprintable():
                    text += event.unicode             # letras, números e espaço viram texto

            elif tela == "cartas":
                # teclas 1, 2 e 3 escolhem uma das cartas da tela
                if event.key in (pygame.K_1, pygame.K_2, pygame.K_3):
                    carta = cartas_oferecidas[event.key - pygame.K_1]
                    aplicar_carta(carta, heroi, bonus)
                    tela = "mapa"

            elif tela == "fim" or tela == "derrota":
                if event.key == pygame.K_RETURN:
                    running = False                   # ENTER nas telas finais fecha o jogo

    # ===== 2) ATUALIZAR: mover o jogador, checar colisão e o relógio do turno =====
    if tela == "mapa":
        # get_pressed() diz quais teclas estão SEGURADAS agora. Por isso o boneco anda
        # continuamente. Com KEYDOWN ele só andaria uma vez por aperto.
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            jogador.x -= VELOCIDADE
        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            jogador.x += VELOCIDADE
        if teclas[pygame.K_UP] or teclas[pygame.K_w]:
            jogador.y -= VELOCIDADE
        if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
            jogador.y += VELOCIDADE

        jogador.clamp_ip(screen.get_rect())           # impede o jogador de sair da janela

        # o jogador encostou em algum inimigo? colliderect = "esses dois retângulos se sobrepõem?"
        for inimigo in inimigos:
            if jogador.colliderect(inimigo.rect):
                inimigo_atual = inimigo               # guarda QUEM é o adversário
                text = ""                             # limpa o que estava digitado
                mensagem = ""
                inicio_turno = pygame.time.get_ticks()   # o relógio do primeiro turno começa agora
                tela = "batalha"
                break                                 # já achou um, não precisa olhar os outros

    elif tela == "batalha" and not inimigo_derrotado(inimigo_atual):
        # passou o tempo do turno sem o jogador agir? perde o turno (o inimigo ataca)
        segundos = (pygame.time.get_ticks() - inicio_turno) / 1000
        if segundos >= bonus["tempo"]:
            mensagem = encerrar_turno("Tempo esgotado! Você perdeu o turno.", inimigo_atual, heroi)
            text = ""
            inicio_turno = pygame.time.get_ticks()
            if not heroi.esta_vivo():
                tela = "derrota"

    # ===== 3) DESENHAR: cada tela tem a sua função (cada uma já faz o seu flip) =====
    if tela == "menu":
        desenhar_menu(screen, fonte, fonte_pequena, fundo_inicio=fundo_inicio, botao_comecar=botao_comecar, botao_sair=botao_sair, mouse_pos=pygame.mouse.get_pos())
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if botao_comecar.collidepoint(event.pos):
                tela = "classe"
            elif botao_sair.collidepoint(event.pos):
                running = False
    elif tela == "classe":
        desenhar_classe(screen, fonte_pequena, fonte_sub, fundo_inicio, CLASSES, HABILIDADES, classe_magos, mouse_pos=pygame.mouse.get_pos())
        indice_escolhido = None
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for i, card in enumerate(classe_magos):
                if card.collidepoint(event.pos):
                    indice_escolhido = i
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                indice_escolhido = 0
            elif event.key == pygame.K_2:
                indice_escolhido = 1
            elif event.key == pygame.K_3:
                indice_escolhido = 2
    elif tela == "mapa":
        desenhar_mapa(screen, fonte_pequena, jogador, inimigos)
    elif tela == "batalha":
        # math.ceil arredonda pra cima: 9.2s restantes aparece como 10
        tempo_restante = max(0, math.ceil(bonus["tempo"] - (pygame.time.get_ticks() - inicio_turno) / 1000))
        desenhar(screen, fonte, fonte_pequena, text, inimigo_atual, heroi, mensagem,
                 habilidades_heroi, tempo_restante)
    elif tela == "cartas":
        desenhar_cartas(screen, fonte, fonte_pequena, cartas_oferecidas)
    elif tela == "fim":
        desenhar_fim(screen, fonte)
    elif tela == "derrota":
        desenhar_derrota(screen, fonte)

    clock.tick(60)                                    # espera o tempo certo pra manter 60 quadros/s

pygame.quit()