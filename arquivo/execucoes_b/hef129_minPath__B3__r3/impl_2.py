def minPath(grid, k):
    # Estratégia alternativa: programação dinâmica sobre "melhor sequência
    # lexicográfica de comprimento restante r a partir de cada célula".
    # Como cada valor 1..N*N é único, a sequência mínima é determinada
    # greedily pelo menor vizinho em cada passo, mas aqui calculamos a
    # melhor sequência completa via DP de trás para frente e escolhemos
    # a menor entre todas as células iniciais.
    n = len(grid)

    def vizinhos(i, j):
        for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ni, nj = i + di, j + dj
            if 0 <= ni < n and 0 <= nj < n:
                yield ni, nj

    # best[r][i][j] = lista lexicograficamente mínima de comprimento r
    # começando em (i, j) (inclui o valor da própria célula).
    best_prev = {}
    for i in range(n):
        for j in range(n):
            best_prev[(i, j)] = [grid[i][j]]

    for r in range(2, k + 1):
        best_cur = {}
        for i in range(n):
            for j in range(n):
                candidato = None
                for ni, nj in vizinhos(i, j):
                    cand = [grid[i][j]] + best_prev[(ni, nj)]
                    if candidato is None or cand < candidato:
                        candidato = cand
                best_cur[(i, j)] = candidato
        best_prev = best_cur

    resultado = None
    for i in range(n):
        for j in range(n):
            cand = best_prev[(i, j)]
            if resultado is None or cand < resultado:
                resultado = cand
    return list(resultado)
