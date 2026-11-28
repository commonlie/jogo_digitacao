import pygame
import random 
from elementos import calculo_dano_elemental

CORES_ELEMENTO = {"fogo": (220, 70, 40), "agua": (60, 120, 230), "terra": (140, 100, 60)}

class Entidades:
    def __init__(self, nome, vida, mana, ataque, defesa, elemento, critico, esquiva, caminho_sprite=None, pos=(0, 0)):
        self.nome = nome
        self.vida = vida
        self.mana = mana
        self.ataque = ataque
        self.defesa = defesa
        self.elemento = elemento


        self.critico = 0.15 
        self.esquiva = esquiva

        # Parte visual do Pygame
        if caminho_sprite:
            self.image = pygame.image.load(caminho_sprite).convert_alpha()
        else:
            self.image = pygame.Surface((50, 50))
            self.image.fill(CORES_ELEMENTO.get(elemento, (200, 60, 60)))
        self.rect = self.image.get_rect(topleft=pos)

    def esta_vivo(self):
        return self.vida > 0

    def uso_mana(self, custo):
        if self.mana >= custo:
            self.mana -= custo
            return True
        return False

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
        if random.randint(1, 100) <= self.esquiva:
            return 0, "Esquivou!"
        dano_final = calculo_dano_elemental(
            ataque=ataque_bruto, defesa=self.defesa,
            elemento_ataque=elemento_ataque, elemento_defesa=self.elemento)
        self.vida = max(0, self.vida - dano_final)
        return dano_final, ""

    


