def digits(n):
    # Estratégia alternativa: trabalhar sobre a representação em string,
    # filtrando os dígitos ímpares e reduzindo-os com multiplicação acumulada.
    odd_digits = [int(ch) for ch in str(n) if int(ch) % 2 == 1]
    if not odd_digits:
        return 0
    product = 1
    for d in odd_digits:
        product *= d
    return product
