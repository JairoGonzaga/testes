def minPath(grid, k):
    # Estratégia alternativa: programação dinâmica sobre "melhor sequência
    # lexicográfica de comprimento restante r a partir de cada célula".
    # Como todos os valores são distintos, a sequência mínima a partir de uma
    # célula com r passos restantes é determinada de forma única.
    n = len(grid)
    if n == 0:
        return []

    # Vizinhos de cada célula (apenas dentro do grid)
    def neighbors(i, j):
        for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ni, nj = i + di, j + dj
            if 0 <= ni < n and 0 <= nj < n:
                yield ni, nj

    # best[r][i][j] = lista lexicograficamente mínima de comprimento r
    # começando na célula (i, j), incluindo o valor dessa célula.
    best = [[[None] * n for _ in range(n)] for _ in range(k + 1)]
    for i in range(n):
        for j in range(n):
            best[1][i][j] = [grid[i][j]]

    for r in range(2, k + 1):
        for i in range(n):
            for j in range(n):
                candidato = None
                for ni, nj in neighbors(i, j):
                    sub = best[r - 1][ni][nj]
                    if candidato is None or sub < candidato:
                        candidato = sub
                best[r][i][j] = [grid[i][j]] + candidato

    resultado = None
    for i in range(n):
        for j in range(n):
            if resultado is None or best[k][i][j] < resultado:
                resultado = best[k][i][j]
    return resultado
