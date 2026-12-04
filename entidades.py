import pygame
import random 
from elementos import calculo_dano_elemental


<<<<<<< HEAD

class Entidades:
    def __init__(self, nome, vida, mana, ataque, defesa, elemento, critico, esquiva, caminho_sprite=None, pos=(0, 0)):
        self.nome = nome
        self.vida = vida
        self.vida_max = vida
        self.mana = mana
        self.mana_max = mana
        self.ataque = ataque
        self.defesa = defesa
        self.elemento = elemento
        self.defendendo = False


        self.critico = critico
        self.esquiva = esquiva

        # Parte visual do Pygame
        # self.image = pygame.image.load(caminho_sprite).convert_alpha()
        # self.rect = self.image.get_rect(topleft=pos)

        if caminho_sprite:
            self.image = pygame.image.load(caminho_sprite).convert_alpha()
        else:
            self.image = pygame.Surface((80, 80))
            self.image.fill((180, 70, 70))
        self.rect = self.image.get_rect(topleft=pos)

    def esta_vivo(self):
        return self.vida > 0

    def iniciar_turno(self):
        """Reseta estados temporários de 1 rodada ao chegar a vez da entidade."""
        self.defendendo = False

    def defender(self):
        self.defendendo = True
        self.recuperar_mana(10)
        return f"{self.nome} entrou em postura defensiva e recuperou mana!"

    def curar(self, quantidade = 15):
        vida_anterior = self.vida
        self.vida = min(self.vida_max, self.vida + quantidade)
        curado = self.vida - vida_anterior
        return f"{self.nome} recuperou {curado} de vida!"
=======
class Entidades:
    def __init__(self, nome, vida, mana, ataque, defesa, elemento, critico, esquiva, caminho_sprite, pos=(0, 0)):
        self.nome = nome
        self.vida = vida
        self.mana = mana
        self.ataque = ataque
        self.defesa = defesa
        self.elemento = elemento


        self.critico = 0.15 
        self.esquiva = esquiva

        # Parte visual do Pygame
        self.image = pygame.image.load(caminho_sprite).convert_alpha()
        self.rect = self.image.get_rect(topleft=pos)

    def esta_vivo(self):
        return self.hp > 0
>>>>>>> rodrigo_develop

    def uso_mana(self, custo):
        if self.mana >= custo:
            self.mana -= custo
            return True
        return False

<<<<<<< HEAD
    def recuperar_mana(self, quantidade = 15):
        mana_anterior = self.mana
        self.mana = min(self.mana_max, self.mana + quantidade)
        mana_recuperada = self.mana - mana_anterior
        return f"{self.nome} recuperou {mana_recuperada} de mana!"

    def calcular_ataque_total(self):
        foi_critico = random.uniform(0, 100) < self.critico #defini se foi critico 
        dano_bruto = self.ataque * 1.5 if foi_critico else self.ataque #aumenta o valor do dano bruto em caso de critico
        return dano_bruto, foi_critico #retorna o dano com ou em critico e o bool se foi critico 
    
    def atacar(self, alvo, multiplicador=1.0):
        dano_bruto, foi_critico = self.calcular_ataque_total() #recebe os valores da função calcular_ataque_total
        dano_bruto *= multiplicador
        
        dano_final, status = alvo.receber_dano(dano_bruto, self.elemento) #faz o ataque, alo tenta esquiva e recebe texto de aviso, puxando tudo da função receber_dano. 
=======
    def recuperar_mana(self):
        self.mana += 20
        return self.mana

    #ENTENDER, PEGADO DIRETAMENTE DO GEMINI
    def calcular_ataque_total(self):
        """Rola a chance de crítico e retorna (dano_bruto, foi_critico)."""
        foi_critico = random.uniform(0, 100) < self.critico
        dano_bruto = self.ataque * 1.5 if foi_critico else self.ataque
        return dano_bruto, foi_critico
    
     #ENTENDER, PEGADO DIRETAMENTE DO GEMINI
    def atacar(self, alvo, bonus_dano=0, elemento_ataque=None):
        """Executa um ataque completo (crítico + elemento + esquiva)."""
        elem = elemento_ataque if elemento_ataque else self.elemento
        dano_bruto, foi_critico = self.calcular_ataque_total()
        dano_bruto += bonus_dano
        
        dano_final, status = alvo.receber_dano(dano_bruto, elem)
>>>>>>> rodrigo_develop
        
        if status == "Esquivou!":
            return f"{alvo.nome} esquivou do ataque de {self.nome}!"
        
        detalhes = []
        if foi_critico:
            detalhes.append("Crítico!")
        if status:
            detalhes.append(status)
            
        extra = f" ({' '.join(detalhes)})" if detalhes else ""
        return f"{self.nome} causou {dano_final} de dano em {alvo.nome}.{extra}"
   
    def receber_dano(self, ataque_bruto, elemento_ataque="neutro"):
<<<<<<< HEAD
        if random.uniform(0, 100) < self.esquiva: #testa a esquiva
            return 0, "Esquivou!"

        dano_final, efeito = calculo_dano_elemental(
=======
        if random.randint(0, 100) <= self.esquiva:
            return 0

        dano_final = calculo_dano_elemental(
>>>>>>> rodrigo_develop
            ataque = ataque_bruto,
            defesa = self.defesa,
            elemento_ataque = elemento_ataque,
            elemento_defesa = self.elemento
        )
<<<<<<< HEAD
        self.vida = max(0, self.vida - dano_final)
        return dano_final, efeito

    def conjurar(self, alvo, custo_mana, multiplicador=1.0, tipo="ataque"):
        if self.uso_mana(custo_mana):
            if tipo == "ataque":
                return self.atacar(alvo, multiplicador)
            elif tipo == "curar":
                valor_cura = int(self.ataque * multiplicador)
                return alvo.curar(valor_cura)
        return None
=======
        self.hp = max(0, self.hp - dano_final)
        return dano_final

    


>>>>>>> rodrigo_develop
