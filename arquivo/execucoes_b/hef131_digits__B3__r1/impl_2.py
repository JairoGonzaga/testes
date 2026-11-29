def digits(n):
    # Estratégia alternativa: trabalhar com a representação em string,
    # acumulando o produto dos dígitos ímpares via redução funcional.
    from functools import reduce

    s = str(abs(int(n)))
    odd_digits = [int(c) for c in s if int(c) % 2 == 1]

    if not odd_digits:
        return 0

    return reduce(lambda acc, d: acc * d, odd_digits, 1)
