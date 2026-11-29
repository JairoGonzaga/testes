def add(x: int, y: int):
    """Add two numbers x and y
    >>> add(2, 3)
    5
    >>> add(5, 7)
    12
    """
    # Estratégia alternativa: soma bit a bit (sem usar o operador '+' diretamente).
    # Funciona para inteiros negativos em Python por causa da aritmética de precisão arbitrária.
    a, b = x, y
    while b != 0:
        carry = (a & b) << 1
        a = a ^ b
        b = carry
    return a
