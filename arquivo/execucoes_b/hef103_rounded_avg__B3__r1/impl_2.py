def rounded_avg(n, m):
    # Estratégia alternativa: média via soma de progressão aritmética (fórmula fechada),
    # arredondamento half-up com aritmética inteira e conversão binária via format.
    if n > m:
        return -1
    count = m - n + 1
    total = (n + m) * count  # 2 * soma(n..m)
    # média = total / (2 * count); arredondamento para o inteiro mais próximo (half-up)
    denom = 2 * count
    avg_rounded = (2 * total + denom) // (2 * denom)
    return format(avg_rounded, "b").join(["0b", ""])
