def choose_num(x, y):
    # Estratégia alternativa: em vez de iterar de y para x, calcula-se
    # diretamente o maior par <= y e verifica-se se ele ainda está em [x, y].
    # Se y for par, ele próprio é o candidato; se for ímpar, o candidato é y - 1.
    candidate = y if y % 2 == 0 else y - 1
    if candidate >= x and candidate >= 0:
        return candidate
    return -1
