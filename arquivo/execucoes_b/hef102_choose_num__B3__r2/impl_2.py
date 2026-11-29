def choose_num(x, y):
    # Estratégia alternativa: em vez de iterar de y até x, calcula diretamente
    # o maior candidato par possível e verifica se ele cai dentro do intervalo.
    if x > y:
        return -1
    candidato = y if y % 2 == 0 else y - 1
    return candidato if candidato >= x else -1
