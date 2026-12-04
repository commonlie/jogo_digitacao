import pygame
from batalha import usar_habilidade, inimigo_derrotado
from desenho import desenhar_menu, desenhar_mapa, desenhar, desenhar_fim
from inimigos import criar_ondas, MANA_MAXIMA

pygame.init()

screen = pygame.display.set_mode(size=(800, 600))     # cria a janela
clock = pygame.time.Clock()                           # relógio: limita o jogo a 60 quadros por segundo

fonte = pygame.font.Font(None, 60)                    # fontes criadas UMA vez, fora do laço
fonte_pequena = pygame.font.Font(None, 30)

VELOCIDADE = 5                                        # pixels que o jogador anda por quadro
POSICAO_INICIAL = (50, 275)                           # onde o jogador nasce no mapa

# ---------- ESTADO DO JOGO (tudo que muda durante a partida) ----------
tela = "menu"                       # em qual tela estamos: "menu", "mapa", "batalha" ou "fim"
running = True                      # "interruptor" do jogo
text = ""                           # o que o jogador digitou até agora (na batalha)
players_mana = MANA_MAXIMA          # mana do jogador

jogador = pygame.Rect(POSICAO_INICIAL[0], POSICAO_INICIAL[1], 40, 40)   # retângulo do jogador no mapa

ondas = criar_ondas()               # [onda dos 3 inimigos, onda do mini boss, onda do boss]
onda_atual = 0                      # em qual onda estamos (0, 1 ou 2)
inimigos = ondas[onda_atual]        # inimigos que estão no mapa AGORA
inimigo_atual = None                # o inimigo que o jogador está enfrentando na batalha

# ---------- LAÇO PRINCIPAL ----------
while running:

    # ===== 1) EVENTOS: o que o jogador fez? =====
    for event in pygame.event.get():
        if event.type == pygame.QUIT:                 # fechar a janela funciona em QUALQUER tela
            running = False

        if event.type == pygame.KEYDOWN:              # uma tecla foi apertada

            # degrau 2: em qual tela estamos? (if/elif lado a lado)
            if tela == "menu":
                if event.key == pygame.K_RETURN:
                    tela = "mapa"                     # um "=" só: MUDA o valor

            # na tela "mapa" não tem nada aqui: andar é tratado mais abaixo (teclas seguradas)

            elif tela == "batalha":
                if inimigo_derrotado(inimigo_atual["vida"]):
                    # inimigo morreu: o único botão que vale é ENTER, pra voltar ao mapa
                    if event.key == pygame.K_RETURN:
                        inimigos.remove(inimigo_atual)    # tira o inimigo derrotado do mapa
                        players_mana = MANA_MAXIMA        # (provisório) recupera a mana
                        tela = "mapa"

                        # se não sobrou ninguém no mapa, vem a próxima onda
                        if len(inimigos) == 0:
                            onda_atual += 1
                            if onda_atual < len(ondas):
                                inimigos = ondas[onda_atual]
                                jogador.topleft = POSICAO_INICIAL   # volta o jogador pro começo
                            else:
                                tela = "fim"                        # acabaram as ondas: ganhou!

                elif event.key == pygame.K_BACKSPACE:
                    text = text[:-1]                  # apaga a última letra
                elif event.key == pygame.K_RETURN:
                    # Enter = "lançar a habilidade" no inimigo da batalha.
                    # inimigo_atual é um dicionário: mudar a "vida" dele aqui também muda
                    # o inimigo que está na lista "inimigos" (é o MESMO dicionário).
                    inimigo_atual["vida"], players_mana = usar_habilidade(text, inimigo_atual["vida"], players_mana)
                    text = ""
                else:
                    text += event.unicode             # qualquer outra tecla vira letra

            elif tela == "fim":
                if event.key == pygame.K_RETURN:
                    running = False                   # ENTER na tela final fecha o jogo

    # ===== 2) ATUALIZAR: mover o jogador e checar colisão (só no mapa) =====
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
            if jogador.colliderect(inimigo["rect"]):
                inimigo_atual = inimigo               # guarda QUEM é o adversário
                text = ""                             # limpa o que estava digitado
                tela = "batalha"
                break                                 # já achou um, não precisa olhar os outros

    # ===== 3) DESENHAR: cada tela tem a sua função (cada uma já faz o seu flip) =====
    if tela == "menu":
        desenhar_menu(screen, fonte, fonte_pequena)
    elif tela == "mapa":
        desenhar_mapa(screen, fonte_pequena, jogador, inimigos)
    elif tela == "batalha":
        desenhar(screen, fonte, text, inimigo_atual["vida"], players_mana,
                 inimigo_derrotado(inimigo_atual["vida"]), inimigo_atual["nome"])
    elif tela == "fim":
        desenhar_fim(screen, fonte)

    clock.tick(60)                                    # espera o tempo certo pra manter 60 quadros/s

pygame.quit()
