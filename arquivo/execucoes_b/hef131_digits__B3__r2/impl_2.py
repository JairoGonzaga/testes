def digits(n):
    # Estratégia alternativa: processar os dígitos via string e reduzir
    # acumulando o produto apenas dos dígitos ímpares, com flag de existência.
    from functools import reduce

    odd_digits = [int(ch) for ch in str(abs(n)) if int(ch) % 2 == 1]
    if not odd_digits:
        return 0
    return reduce(lambda acc, d: acc * d, odd_digits, 1)
