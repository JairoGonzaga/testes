def solve(N):
    # Estratégia alternativa: soma dos dígitos via divisão sucessiva por 10
    # (em vez de converter para str e iterar), depois conversão para binário
    # via formatação com bin() e remoção do prefixo "0b".
    total = 0
    n = N
    while n > 0:
        total += n % 10
        n //= 10
    # Caso N = 0: a soma é 0, cuja representação binária é "0"
    return bin(total)[2:]
