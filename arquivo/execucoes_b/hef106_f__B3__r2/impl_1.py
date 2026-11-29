def f(n):
    """
    Retorna uma lista de tamanho n, onde o elemento de índice i (começando em 1)
    é o fatorial de i se i for par, ou a soma de 1 até i se i for ímpar.
    """
    resultado = []
    for i in range(1, n + 1):
        if i % 2 == 0:
            fatorial = 1
            for k in range(1, i + 1):
                fatorial *= k
            resultado.append(fatorial)
        else:
            resultado.append(sum(range(1, i + 1)))
    return resultado
