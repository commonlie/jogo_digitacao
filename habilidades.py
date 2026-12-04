HABILIDADES = {
    "fogo": {
        "Bola de fogo":       {"custo": 5,  "mult": 1.0, "tipo": "ataque"},
        "Lanca chamas":       {"custo": 8,  "mult": 1.3, "tipo": "ataque"},
        "Super bola de fogo": {"custo": 10, "mult": 1.5, "tipo": "ataque"},
        "Chama curativa":     {"custo": 8,  "mult": 0.8, "tipo": "curar"},
    },
    "agua": {
        "Jato dagua":         {"custo": 5,  "mult": 1.0, "tipo": "ataque"},
        "Onda":               {"custo": 8,  "mult": 1.3, "tipo": "ataque"},
        "Tsunami":            {"custo": 10, "mult": 1.5, "tipo": "ataque"},
        "Chuva curativa":     {"custo": 8,  "mult": 0.8, "tipo": "curar"},
    },
    "terra": {
        "Pedrada":            {"custo": 5,  "mult": 1.0, "tipo": "ataque"},
        "Terremoto":          {"custo": 8,  "mult": 1.3, "tipo": "ataque"},
        "Avalanche":          {"custo": 10, "mult": 1.5, "tipo": "ataque"},
        "Raizes curativas":   {"custo": 8,  "mult": 0.8, "tipo": "curar"},
    },
}

# Dados da tela de escolha de classe: nome na tela e cor do quadrado.
CLASSES = [
    {"elemento": "fogo",  "nome": "FOGO",  "cor": (220, 70, 40)},
    {"elemento": "agua",  "nome": "ÁGUA",  "cor": (60, 120, 230)},
    {"elemento": "terra", "nome": "TERRA", "cor": (140, 100, 60)},
]