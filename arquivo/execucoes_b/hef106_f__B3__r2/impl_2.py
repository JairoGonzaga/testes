def f(n):
    # Estratégia diferente: acumulação incremental.
    # Mantemos o fatorial e a soma correntes, atualizando-os a cada i
    # (1-indexado), em vez de recalcular cada valor do zero.
    result = []
    fact = 1  # i! acumulado
    soma = 0  # 1 + 2 + ... + i acumulado
    for i in range(1, n + 1):
        fact *= i
        soma += i
        if i % 2 == 0:
            result.append(fact)
        else:
            result.append(soma)
    return result
