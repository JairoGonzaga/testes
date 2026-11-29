def solve(N):
    # Estratégia alternativa: soma dos dígitos via divisão sucessiva por 10
    # (em vez de converter para string), e conversão para binário via
    # subtração de potências de 2 em ordem decrescente.
    total = 0
    n = N
    while n > 0:
        total += n % 10
        n //= 10

    if total == 0:
        return "0"

    # Maior potência de 2 não excedendo total
    power = 1
    while power * 2 <= total:
        power *= 2

    bits = []
    while power > 0:
        if total >= power:
            bits.append("1")
            total -= power
        else:
            bits.append("0")
        power //= 2

    return "".join(bits)
