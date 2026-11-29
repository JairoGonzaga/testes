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
    # Estratégia alternativa: acumula o produto de fatoriais de forma iterativa,
    # mantendo o fatorial corrente em vez de recalculá-lo a cada termo.
    result = 1
    current = 1  # armazena k! à medida que k cresce de 1 até n
    for k in range(1, n + 1):
        current *= k          # agora current == k!
        result *= current     # multiplica pelo termo k!
    return result
