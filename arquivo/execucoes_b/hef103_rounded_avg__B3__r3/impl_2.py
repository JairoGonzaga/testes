def rounded_avg(n, m):
    # Estratégia alternativa: soma por fórmula de progressão aritmética
    # em vez de iterar, e arredondamento half-up com aritmética inteira.
    if n > m:
        return -1
    count = m - n + 1
    total = (n + m) * count  # soma dos inteiros de n a m, multiplicada por 2
    # média = total / (2 * count); arredondamento half-up para inteiro:
    # floor((2*total + 2*count) / (4*count)) == floor(total/(2*count) + 1/2)
    avg_rounded = (2 * total + 2 * count) // (4 * count)
    return bin(avg_rounded)
