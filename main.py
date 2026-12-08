import math
import pygame
from PIL import Image
from batalha import usar_habilidade, encerrar_turno, inimigo_derrotado
from desenho import (desenhar_menu, desenhar_classe, desenhar_mapa, desenhar,
                     desenhar_cartas, desenhar_fim, desenhar_derrota)
from habilidades import HABILIDADES, CLASSES
from inimigos import criar_ondas, MANA_MAXIMA
from entidades import Entidades
from cartas import sortear_cartas, aplicar_carta
from animacao import carregar_frames, frame_atual

pygame.init()

clock = pygame.time.Clock()
screen = pygame.display.set_mode(size=(1280, 720))

# ---------- SPRITES DOS MAGOS (carregados UMA vez, depois do set_mode) ----------
# um mago de cada cor: fogo = vermelho, agua = azul, terra = marrom
SPRITES_HEROI = {}
for classe in CLASSES:
    el = classe["elemento"]
    SPRITES_HEROI[el] = {
        "menu":           carregar_frames(f"mago_{el}_idle_", 4, 4),    # 4 = aumenta o desenho 4x
        "parado_mapa":    carregar_frames(f"mago_{el}_idle_", 4, 4),
        "andando_mapa":   carregar_frames(f"mago_{el}_run_", 4, 4),
        "parado_batalha": carregar_frames(f"mago_{el}_idle_", 4, 8),
        "dano_batalha":   carregar_frames(f"mago_{el}_hit_", 1, 8),
    }

# valores iniciais (trocam quando o jogador escolhe a classe)
heroi_parado_mapa = SPRITES_HEROI[CLASSES[0]["elemento"]]["parado_mapa"]
heroi_andando_mapa = SPRITES_HEROI[CLASSES[0]["elemento"]]["andando_mapa"]
heroi_parado_batalha = SPRITES_HEROI[CLASSES[0]["elemento"]]["parado_batalha"]
heroi_dano_batalha = SPRITES_HEROI[CLASSES[0]["elemento"]]["dano_batalha"]

img_jogo = pygame.image.load("imagens/fundo_jogo.jpg").convert()
fundo_mapa = pygame.transform.scale(img_jogo, (1280, 720))

img_derrota = pygame.image.load("imagens/fundo_derrota.jpg").convert()
fundo_derrota = pygame.transform.scale(img_derrota, (1280, 720))

img_monstros = pygame.image.load("imagens/fundo_monstros.jpeg").convert()
fundo_monstros = pygame.transform.scale(img_monstros, (1280, 720))
# fundo_monstros = pygame.transform.scale(
#     pygame.transform.scale(fundo_monstros, (640, 360)),
#     (1280, 720)
# )

def animacao_gif(caminho, tamanho_tela):
    gif = Image.open(caminho)
    frames = []

    for i in range(gif.n_frames):
        gif.seek(i)
        frame = gif.convert("RGBA")
        surf = pygame.image.fromstring(
            frame.tobytes(), frame.size, "RGBA"
        ).convert_alpha()
        surf = pygame.transform.scale(surf, tamanho_tela)
        frames.append(surf)
    return frames

gif_vitoria = animacao_gif("imagens/gif_vitoria.gif", screen.get_size())
gif_derrota = animacao_gif("imagens/gif_derrota.gif", screen.get_size())
indice_frame = 0 
ultimo_tempo = pygame.time.get_ticks()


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


fonte_botao = pygame.font.SysFont("Impact", 44)
fonte = pygame.font.SysFont("snapitc", 72)
fonte_sub = pygame.font.SysFont("swiss721extended", 34)                      # fontes criadas UMA vez, fora do laço
fonte_pequena = pygame.font.SysFont("tempussansitc", 22)
fonte_fim = pygame.font.SysFont("Impact", 72)

VELOCIDADE = 5                                        # pixels que o jogador anda por quadro
POSICAO_INICIAL = (100, 370)                           # onde o jogador nasce no mapa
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

olhando_esquerda = False            # pro herói virar pro lado que está andando
img_heroi_mapa = heroi_parado_mapa[0]   # o desenho do herói neste quadro (muda com a animação)
vida_vista = 0                      # vida do herói no quadro anterior (pra perceber que ele levou dano)
dano_ate = 0                        # até quando mostrar o herói "machucado" (em milissegundos)
vida_inimigo_vista = 0              # vida do inimigo no quadro anterior (pra perceber que ele levou dano)
dano_inimigo_ate = 0                # até quando o inimigo fica piscando de vermelho (em milissegundos)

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

        indice_escolhido = None                       # qual classe foi escolhida neste evento (0, 1 ou 2)

        # ----- cliques do mouse (só o botão esquerdo) -----
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if tela == "menu":
                if botao_comecar.collidepoint(event.pos):
                    tela = "classe"
                elif botao_sair.collidepoint(event.pos):
                    running = False
            elif tela == "classe":
                for i, card in enumerate(classe_magos):
                    if card.collidepoint(event.pos):
                        indice_escolhido = i             # clicou no card do mago i

        if event.type == pygame.KEYDOWN:              # uma tecla foi apertada

            if tela == "menu":
                if event.key == pygame.K_RETURN:
                    tela = "classe"

            elif tela == "classe":
                # teclas 1, 2 e 3 também escolhem a classe (fogo, água, terra)
                if event.key in (pygame.K_1, pygame.K_2, pygame.K_3):
                    indice_escolhido = event.key - pygame.K_1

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

        # ----- classe escolhida (por clique ou por tecla): cria o herói e vai pro mapa -----
        if tela == "classe" and indice_escolhido is not None:
            elemento = CLASSES[indice_escolhido]["elemento"]
            # nome, vida, mana, ataque, defesa, elemento, crítico%, esquiva%
            heroi = Entidades("Herói", 100, MANA_MAXIMA, 20, 3, elemento, 15, 10, pos=POSICAO_INICIAL)
            habilidades_heroi = HABILIDADES[elemento]
            # pega os desenhos do mago da cor da classe escolhida
            sprites = SPRITES_HEROI[elemento]
            heroi_parado_mapa = sprites["parado_mapa"]
            heroi_andando_mapa = sprites["andando_mapa"]
            heroi_parado_batalha = sprites["parado_batalha"]
            heroi_dano_batalha = sprites["dano_batalha"]
            tela = "mapa"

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

        # animação do herói: andando ou parado? virado pra qual lado?
        esquerda = teclas[pygame.K_LEFT] or teclas[pygame.K_a]
        direita = teclas[pygame.K_RIGHT] or teclas[pygame.K_d]
        andando = esquerda or direita or teclas[pygame.K_UP] or teclas[pygame.K_w] or teclas[pygame.K_DOWN] or teclas[pygame.K_s]
        if esquerda:
            olhando_esquerda = True
        elif direita:
            olhando_esquerda = False
        img_heroi_mapa = frame_atual(heroi_andando_mapa if andando else heroi_parado_mapa)
        if olhando_esquerda:
            img_heroi_mapa = pygame.transform.flip(img_heroi_mapa, True, False)   # espelha a imagem

        # o jogador encostou em algum inimigo? colliderect = "esses dois retângulos se sobrepõem?"
        for inimigo in inimigos:
            if jogador.colliderect(inimigo.rect):
                inimigo_atual = inimigo               # guarda QUEM é o adversário
                text = ""                             # limpa o que estava digitado
                mensagem = ""
                vida_vista = heroi.vida               # começa a vigiar a vida do herói
                dano_ate = 0
                vida_inimigo_vista = inimigo_atual.vida   # começa a vigiar a vida do inimigo
                dano_inimigo_ate = 0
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
        desenhar_menu(screen, fonte, fonte_pequena, fonte_botao, fundo_inicio=fundo_inicio, botao_comecar=botao_comecar, botao_sair=botao_sair, mouse_pos=pygame.mouse.get_pos())
    elif tela == "classe":
        desenhar_classe(screen, fonte_pequena, fonte_sub, fundo_inicio, CLASSES, HABILIDADES, classe_magos,
                        mouse_pos=pygame.mouse.get_pos(),
                        frames_classes=[SPRITES_HEROI[c["elemento"]]["menu"] for c in CLASSES])
    elif tela == "mapa":
        desenhar_mapa(screen, fonte_pequena, jogador, inimigos, img_heroi_mapa, fundo_monstros)
    elif tela == "batalha":
        # math.ceil arredonda pra cima: 9.2s restantes aparece como 10
        tempo_restante = max(0, math.ceil(bonus["tempo"] - (pygame.time.get_ticks() - inicio_turno) / 1000))
        # levou dano neste quadro? então mostra o frame "hit" por 0,4 segundo
        if heroi.vida < vida_vista:
            dano_ate = pygame.time.get_ticks() + 400
        vida_vista = heroi.vida
        if pygame.time.get_ticks() < dano_ate:
            img_heroi_batalha = heroi_dano_batalha[0]
        else:
            img_heroi_batalha = frame_atual(heroi_parado_batalha)
        # mesma ideia do herói: a vida do inimigo caiu desde o último quadro? então ele acabou de apanhar
        if inimigo_atual.vida < vida_inimigo_vista:
            dano_inimigo_ate = pygame.time.get_ticks() + 400     # fica vermelho e tremendo por 0,4 s
        vida_inimigo_vista = inimigo_atual.vida                  # memoriza pra comparar no próximo quadro
        inimigo_machucado = pygame.time.get_ticks() < dano_inimigo_ate   # True enquanto estiver no efeito
        desenhar(screen, fonte, fonte_pequena, text, inimigo_atual, heroi, mensagem,
                 habilidades_heroi, tempo_restante, img_heroi_batalha, fundo_mapa, inimigo_machucado)
    elif tela == "cartas":
        desenhar_cartas(screen, fonte, fonte_pequena, cartas_oferecidas)
    elif tela == "fim":
        indice_frame, ultimo_tempo = desenhar_fim(screen, fonte_fim, gif_vitoria, indice_frame, ultimo_tempo)
    elif tela == "derrota":
        indice_frame, ultimo_tempo = desenhar_derrota(screen, fonte_fim, gif_derrota, indice_frame, ultimo_tempo)

    clock.tick(60)                                    # espera o tempo certo pra manter 60 quadros/s

pygame.quit()