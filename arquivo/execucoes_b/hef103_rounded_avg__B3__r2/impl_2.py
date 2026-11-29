def rounded_avg(n, m):
    # Estratégia alternativa: a média de uma progressão aritmética contígua
    # de n a m é (n + m) / 2. Arredondamento "para o inteiro mais próximo"
    # com empate indo para cima (half-up) é feito por floor((n + m + 1) / 2),
    # evitando ponto flutuante. Depois, a conversão para binário usa format().
    if n > m:
        return -1
    total = n + m
    # (total / 2) arredondado half-up, em aritmética inteira
    rounded = (total + 1) // 2
    return format(rounded, "b").join(["0b", ""])
