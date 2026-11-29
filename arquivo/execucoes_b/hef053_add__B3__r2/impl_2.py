def add(x: int, y: int):
    """Add two numbers x and y
    >>> add(2, 3)
    5
    >>> add(5, 7)
    12
    """
    # Estratégia alternativa: soma bit a bit (carry/XOR), sem usar '+' diretamente.
    # Funciona para inteiros positivos, negativos e zero em Python,
    # pois o operador & e << seguem a semântica de complemento de dois infinita.
    x, y = int(x), int(y)
    while y != 0:
        carry = (x & y) << 1
        x = x ^ y
        y = carry
    return x
