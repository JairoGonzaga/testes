def compare(game, guess):
    # Estratégia alternativa: mapeia cada par (score, palpite) para sua
    # distância via map + operador de subtração absoluta, sem laço explícito.
    # A regra de "acertou -> 0" já está embutida: abs(x - x) == 0.
    return list(map(lambda pair: abs(pair[0] - pair[1]), zip(game, guess)))
