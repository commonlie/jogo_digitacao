import math
import pygame
from PIL import Image
from batalha import usar_habilidade, encerrar_turno, inimigo_derrotado
from desenho import (desenhar_menu, desenhar_classe, desenhar_mapa, desenhar,desenhar_cartas, desenhar_fim, desenhar_derrota)
from habilidades import HABILIDADES, CLASSES
from inimigos import criar_ondas, MANA_MAXIMA
from entidades import Entidades
from cartas import sortear_cartas, aplicar_carta
from animacao import carregar_frames, frame_atual

pygame.init()

clock = pygame.time.Clock()
screen = pygame.display.set_mode(size=(1280, 720))

SPRITES_HEROI = {}
for classe in CLASSES:
    el = classe["elemento"]
    SPRITES_HEROI[el] = {
        "menu":           carregar_frames(f"mago_{el}_idle_", 4, 4),   
        "parado_mapa":    carregar_frames(f"mago_{el}_idle_", 4, 4),
        "andando_mapa":   carregar_frames(f"mago_{el}_run_", 4, 4),
        "parado_batalha": carregar_frames(f"mago_{el}_idle_", 4, 8),
        "dano_batalha":   carregar_frames(f"mago_{el}_hit_", 1, 8),
    }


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


def animacao_gif(caminho, tamanho_tela):
    gif = Image.open(caminho)
    frames = []

    for i in range(gif.n_frames):
        gif.seek(i)
        frame = gif.convert("RGBA")
        surf = pygame.image.fromstring(frame.tobytes(), frame.size, "RGBA").convert_alpha()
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
fonte_sub = pygame.font.SysFont("swiss721extended", 34)                      
fonte_pequena = pygame.font.SysFont("tempussansitc", 22)
fonte_fim = pygame.font.SysFont("Impact", 72)

VELOCIDADE = 5                                        
POSICAO_INICIAL = (100, 370)                          
TEMPO_TURNO = 10                                    


tela = "menu"                       
running = True                      
text = ""                           
mensagem = ""                       

heroi = None                      
habilidades_heroi = {}              
bonus = {"tolerancia": 0, "tempo": TEMPO_TURNO}  
cartas_oferecidas = []            
inicio_turno = 0                   

olhando_esquerda = False          
img_heroi_mapa = heroi_parado_mapa[0] 
vida_vista = 0                     
dano_ate = 0                      
vida_inimigo_vista = 0             
dano_inimigo_ate = 0               

jogador = pygame.Rect(POSICAO_INICIAL[0], POSICAO_INICIAL[1], 40, 40)  

ondas = criar_ondas()              
onda_atual = 0                      
inimigos = ondas[onda_atual]      
inimigo_atual = None            

classe_magos = []
for i in range(3):
    card = pygame.Rect(0, 0, 330, 440)
    card.center = (260 + i * 380, 365)  
    classe_magos.append(card)


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:                 
            running = False

        indice_escolhido = None                     
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if tela == "menu":
                if botao_comecar.collidepoint(event.pos):
                    tela = "classe"
                elif botao_sair.collidepoint(event.pos):
                    running = False
            elif tela == "classe":
                for i, card in enumerate(classe_magos):
                    if card.collidepoint(event.pos):
                        indice_escolhido = i            

        if event.type == pygame.KEYDOWN:             
            if tela == "menu":
                if event.key == pygame.K_RETURN:
                    tela = "classe"
            elif tela == "classe":
                if event.key in (pygame.K_1, pygame.K_2, pygame.K_3):
                    indice_escolhido = event.key - pygame.K_1
            elif tela == "batalha":
                if inimigo_derrotado(inimigo_atual):
                    if event.key == pygame.K_RETURN:
                        inimigos.remove(inimigo_atual)   
                        heroi.mana = heroi.mana_max      
                        heroi.curar(25)                  
                        tela = "mapa"
                        if len(inimigos) == 0:
                            onda_atual += 1
                            if onda_atual < len(ondas):
                                inimigos = ondas[onda_atual]
                                jogador.topleft = POSICAO_INICIAL  
                                cartas_oferecidas = sortear_cartas(3)
                                tela = "cartas"                     
                            else:
                                tela = "fim"                      
                elif event.key == pygame.K_BACKSPACE:
                    text = text[:-1]                  
                elif event.key == pygame.K_RETURN:
                    # Enter = "lançar a habilidade". Devolve a mensagem e se o turno foi gasto.
                    mensagem, perdeu_turno = usar_habilidade(text, heroi, inimigo_atual,habilidades_heroi, bonus["tolerancia"])
                    if perdeu_turno:
                        mensagem = encerrar_turno(mensagem, inimigo_atual, heroi)   
                        inicio_turno = pygame.time.get_ticks()                      
                        if not heroi.esta_vivo():
                            tela = "derrota"
                    text = ""
                elif event.unicode.isprintable():
                    text += event.unicode             
            elif tela == "cartas":
                if event.key in (pygame.K_1, pygame.K_2, pygame.K_3):
                    carta = cartas_oferecidas[event.key - pygame.K_1]
                    aplicar_carta(carta, heroi, bonus)
                    tela = "mapa"

            elif tela == "fim" or tela == "derrota":
                if event.key == pygame.K_RETURN:
                    running = False                   
        if tela == "classe" and indice_escolhido is not None:
            elemento = CLASSES[indice_escolhido]["elemento"]
            heroi = Entidades("Herói", 100, MANA_MAXIMA, 20, 3, elemento, 15, 10, pos=POSICAO_INICIAL)
            habilidades_heroi = HABILIDADES[elemento]
            sprites = SPRITES_HEROI[elemento]
            heroi_parado_mapa = sprites["parado_mapa"]
            heroi_andando_mapa = sprites["andando_mapa"]
            heroi_parado_batalha = sprites["parado_batalha"]
            heroi_dano_batalha = sprites["dano_batalha"]
            tela = "mapa"


    if tela == "mapa":
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            jogador.x -= VELOCIDADE
        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            jogador.x += VELOCIDADE
        if teclas[pygame.K_UP] or teclas[pygame.K_w]:
            jogador.y -= VELOCIDADE
        if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
            jogador.y += VELOCIDADE

        jogador.clamp_ip(screen.get_rect())         

 
        esquerda = teclas[pygame.K_LEFT] or teclas[pygame.K_a]
        direita = teclas[pygame.K_RIGHT] or teclas[pygame.K_d]
        andando = esquerda or direita or teclas[pygame.K_UP] or teclas[pygame.K_w] or teclas[pygame.K_DOWN] or teclas[pygame.K_s]
        if esquerda:
            olhando_esquerda = True
        elif direita:
            olhando_esquerda = False
        img_heroi_mapa = frame_atual(heroi_andando_mapa if andando else heroi_parado_mapa)
        if olhando_esquerda:
            img_heroi_mapa = pygame.transform.flip(img_heroi_mapa, True, False)   

        for inimigo in inimigos:
            if jogador.colliderect(inimigo.rect):
                inimigo_atual = inimigo               
                mensagem = ""
                vida_vista = heroi.vida               
                dano_ate = 0
                vida_inimigo_vista = inimigo_atual.vida   
                dano_inimigo_ate = 0
                inicio_turno = pygame.time.get_ticks()   
                tela = "batalha"
                break                                 
    elif tela == "batalha" and not inimigo_derrotado(inimigo_atual):
        segundos = (pygame.time.get_ticks() - inicio_turno) / 1000
        if segundos >= bonus["tempo"]:
            mensagem = encerrar_turno("Tempo esgotado! Você perdeu o turno.", inimigo_atual, heroi)
            text = ""
            inicio_turno = pygame.time.get_ticks()
            if not heroi.esta_vivo():
                tela = "derrota"

    if tela == "menu":
        desenhar_menu(screen, fonte, fonte_pequena, fonte_botao, fundo_inicio=fundo_inicio, botao_comecar=botao_comecar, botao_sair=botao_sair, mouse_pos=pygame.mouse.get_pos())
    elif tela == "classe":
        desenhar_classe(screen, fonte_pequena, fonte_sub, fundo_inicio, CLASSES, HABILIDADES, classe_magos,
                        mouse_pos=pygame.mouse.get_pos(),
                        frames_classes=[SPRITES_HEROI[c["elemento"]]["menu"] for c in CLASSES])
    elif tela == "mapa":
        desenhar_mapa(screen, fonte_pequena, jogador, inimigos, img_heroi_mapa, fundo_monstros)
    elif tela == "batalha":
        tempo_restante = max(0, math.ceil(bonus["tempo"] - (pygame.time.get_ticks() - inicio_turno) / 1000))
        if heroi.vida < vida_vista:
            dano_ate = pygame.time.get_ticks() + 400
        vida_vista = heroi.vida
        if pygame.time.get_ticks() < dano_ate:
            img_heroi_batalha = heroi_dano_batalha[0]
        else:
            img_heroi_batalha = frame_atual(heroi_parado_batalha)
        if inimigo_atual.vida < vida_inimigo_vista:
            dano_inimigo_ate = pygame.time.get_ticks() + 400     # fica vermelho e tremendo por 0,4 s
        vida_inimigo_vista = inimigo_atual.vida                  # memoriza pra comparar no próximo quadro
        inimigo_machucado = pygame.time.get_ticks() < dano_inimigo_ate   # True enquanto estiver no efeito
        desenhar(screen, fonte, fonte_pequena, text, inimigo_atual, heroi, mensagem, habilidades_heroi, tempo_restante, img_heroi_batalha, fundo_mapa, inimigo_machucado)
    elif tela == "cartas":
        desenhar_cartas(screen, fonte, fonte_pequena, cartas_oferecidas)
    elif tela == "fim":
        indice_frame, ultimo_tempo = desenhar_fim(screen, fonte_fim, gif_vitoria, indice_frame, ultimo_tempo)
    elif tela == "derrota":
        indice_frame, ultimo_tempo = desenhar_derrota(screen, fonte_fim, gif_derrota, indice_frame, ultimo_tempo)
    clock.tick(60)                                  

pygame.quit()