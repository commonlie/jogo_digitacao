# As habilidades ficam numa TABELA (um dicionário de dicionários).
# Para criar uma habilidade nova, é só adicionar uma linha aqui. Nenhum outro arquivo muda.
#
# A chave é o que o jogador DIGITA (sem acento e em minúsculo).
#   "custo": quanta mana gasta
#   "mult":  multiplicador do ataque do herói (1.0 = dano normal, 1.5 = 50% a mais)
#   "tipo":  "ataque" (machuca o inimigo) ou "curar" (recupera vida do herói)
#
# O elemento do dano vem da CLASSE escolhida (o herói de fogo ataca com fogo...),
# porque o atacar() do Entidades usa o elemento de quem ataca.

HABILIDADES = {
    "fogo": {
        "bola de fogo":       {"custo": 5,  "mult": 1.0, "tipo": "ataque"},
        "lanca chamas":       {"custo": 8,  "mult": 1.3, "tipo": "ataque"},
        "super bola de fogo": {"custo": 10, "mult": 1.5, "tipo": "ataque"},
        "chama curativa":     {"custo": 8,  "mult": 0.8, "tipo": "curar"},
    },
    "agua": {
        "jato dagua":         {"custo": 5,  "mult": 1.0, "tipo": "ataque"},
        "onda":               {"custo": 8,  "mult": 1.3, "tipo": "ataque"},
        "tsunami":            {"custo": 10, "mult": 1.5, "tipo": "ataque"},
        "chuva curativa":     {"custo": 8,  "mult": 0.8, "tipo": "curar"},
    },
    "terra": {
        "pedrada":            {"custo": 5,  "mult": 1.0, "tipo": "ataque"},
        "terremoto":          {"custo": 8,  "mult": 1.3, "tipo": "ataque"},
        "avalanche":          {"custo": 10, "mult": 1.5, "tipo": "ataque"},
        "raizes curativas":   {"custo": 8,  "mult": 0.8, "tipo": "curar"},
    },
}

# Dados da tela de escolha de classe: nome na tela e cor do quadrado.
CLASSES = [
    {"elemento": "fogo",  "nome": "FOGO",  "cor": (220, 70, 40)},
    {"elemento": "agua",  "nome": "ÁGUA",  "cor": (60, 120, 230)},
    {"elemento": "terra", "nome": "TERRA", "cor": (140, 100, 60)},
]
