def special_factorial(n):
    """The Brazilian factorial is defined as:
    brazilian_factorial(n) = n! * (n-1)! * (n-2)! * ... * 1!
    where n > 0

    For example:
    >>> special_factorial(4)
    288

    The function will receive an integer as input and should return the special
    factorial of this integer.
    """
    # Estratégia alternativa: acumula o produto de fatoriais de forma incremental,
    # mantendo o fatorial corrente f = k! e multiplicando o resultado por f a cada passo.
    # Para k = n, n-1, ..., 1 temos: resultado = Π_{k=1..n} k!
    resultado = 1
    fatorial_atual = 1  # representa k!
    for k in range(1, n + 1):
        fatorial_atual *= k          # agora fatorial_atual == k!
        resultado *= fatorial_atual  # acumula k! no produto
    return resultado
