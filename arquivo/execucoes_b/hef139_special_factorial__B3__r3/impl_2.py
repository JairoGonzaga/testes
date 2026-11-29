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
    # Estratégia alternativa: acumula os fatoriais incrementalmente de baixo
    # para cima, em vez de calcular cada fatorial separadamente.
    # Para k = 1..n, o fatorial acumulado vale k!, e o produto parcial
    # acumula k! * (k-1)! * ... * 1!.
    result = 1
    factorial_k = 1
    for k in range(1, n + 1):
        factorial_k *= k
        result *= factorial_k
    return result
