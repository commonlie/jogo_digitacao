TABELA_ELEMENTAL = {
    "fogo": {
        "terra": (1.5, 0.75),
        "agua":  (0.75, 1.5),
    },
    "agua": {
        "fogo":  (1.5, 0.75),
        "terra": (0.75, 1.5),
    },
    "terra": {
        "agua":  (1.5, 0.75),
        "fogo":  (0.75, 1.5),
    }
}

def calculo_dano_elemental(ataque, defesa, elemento_ataque, elemento_defesa):
<<<<<<< HEAD
    mult_atk, mult_def = TABELA_ELEMENTAL.get(elemento_ataque, {}).get(elemento_defesa, (1.0, 1.0))
=======
    mult_atk, mult_def = TABELA_ELEMENTAL(elemento_ataque, {}).get(elemento_defesa, (1.0, 1.0))
>>>>>>> rodrigo_develop

    ataque_efetivo = ataque * mult_atk
    defesa_efetiva = defesa * mult_def
    dano_final = max(1, int(ataque_efetivo - defesa_efetiva))

<<<<<<< HEAD
    if mult_atk > 1.0:
        efeito = "Super efetivo!"
    elif mult_atk < 1.0:
        efeito = "Pouco efetivo..."
    else:
        efeito = ""

    return dano_final, efeito

#FINALIZADA ATE O MOMENTO, REVISÃO PARA DAR COMO ENTREGUE E VERIFICAR INTERAÇÃO DURANTE JOGO

=======
    #PODE SER COLOCADO UMA MENSAGEM DE EFEITO PARA SUPER EFETIVO OU POUCO EFETIVO
    return dano_final
>>>>>>> rodrigo_develop



    
        
