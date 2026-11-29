def choose_num(x, y):
    # Estratégia alternativa: em vez de iterar de y para baixo ou calcular
    # diretamente, tomamos o maior inteiro <= y e, se ele for ímpar, descemos
    # uma unidade. Depois verificamos se o candidato ainda está no intervalo [x, y].
    if x > y:
        return -1
    candidate = y if y % 2 == 0 else y - 1
    if candidate >= x and candidate % 2 == 0:
        return candidate
    return -1
