def get_max_triples(n):
    # Calcula a contagem de cada resto (mod 3) dos valores a[i] = i*i - i + 1
    # sem construir o array: o resto depende apenas de i mod 3.
    if n < 3:
        return 0

    counts = [0, 0, 0]
    for i in range(1, n + 1):
        counts[(i * i - i + 1) % 3] += 1

    c0, c1, c2 = counts

    def comb3(x):
        return x * (x - 1) * (x - 2) // 6 if x >= 3 else 0

    # Triplas com soma ≡ 0 (mod 3):
    # (0,0,0), (1,1,1), (2,2,2) e um elemento de cada resto (0,1,2)
    return comb3(c0) + comb3(c1) + comb3(c2) + c0 * c1 * c2
