def minPath(grid, k):
    # Estratégia diferente do óbvio: programação dinâmica por "comprimento restante".
    # Para cada célula, guardamos a menor sequência lexicográfica de tamanho `steps`
    # que pode ser iniciada a partir dela. A resposta ótima é a menor entre todas
    # as células iniciais, com steps = k.
    n = len(grid)

    def neighbors(r, c):
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n:
                yield nr, nc

    # best[steps][(r, c)] = lista lexicograficamente menor de comprimento `steps`
    # começando em (r, c)
    best_prev = {}
    for r in range(n):
        for c in range(n):
            best_prev[(r, c)] = [grid[r][c]]

    for steps in range(2, k + 1):
        best_curr = {}
        for r in range(n):
            for c in range(n):
                candidate = None
                for nr, nc in neighbors(r, c):
                    tail = best_prev[(nr, nc)]
                    if candidate is None or tail < candidate:
                        candidate = tail
                best_curr[(r, c)] = [grid[r][c]] + candidate
        best_prev = best_curr

    result = None
    for r in range(n):
        for c in range(n):
            seq = best_prev[(r, c)]
            if result is None or seq < result:
                result = seq
    return list(result)
