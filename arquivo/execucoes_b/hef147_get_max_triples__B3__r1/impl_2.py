def get_max_triples(n):
    # Contagem por classe de resto módulo 3, sem construir o array.
    # a[i] = i*i - i + 1 para i de 1 a n.
    counts = [0, 0, 0]
    for i in range(1, n + 1):
        counts[(i * i - i + 1) % 3] += 1

    c0, c1, c2 = counts

    def comb3(c):
        # número de escolhas de 3 elementos entre c
        return c * (c - 1) * (c - 2) // 6 if c >= 3 else 0

    # Triplas válidas: todos com mesmo resto, ou um de cada resto (0,1,2)
    return comb3(c0) + comb3(c1) + comb3(c2) + c0 * c1 * c2
