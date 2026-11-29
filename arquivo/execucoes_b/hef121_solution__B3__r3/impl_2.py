def solution(lst):
    # Abordagem alternativa: usa zip sobre pares (índice par, valor) via enumerate
    # e filtra com um generator que soma apenas ímpares em posições pares.
    return sum(
        valor
        for posicao, valor in enumerate(lst)
        if posicao % 2 == 0 and valor % 2 != 0
    )
