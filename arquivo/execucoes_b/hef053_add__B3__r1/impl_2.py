def add(x: int, y: int):
    """Add two numbers x and y
    >>> add(2, 3)
    5
    >>> add(5, 7)
    12
    """
    # Estratégia alternativa: soma bit a bit (sem usar o operador '+' diretamente).
    # Funciona para inteiros negativos em Python por meio de máscara de 64 bits
    # com correção de sinal ao final.
    mask = 0xFFFFFFFFFFFFFFFF
    a, b = x & mask, y & mask
    while b:
        carry = (a & b) << 1
        a = (a ^ b) & mask
        b = carry & mask
    # Converte de volta para inteiro com sinal (complemento de dois de 64 bits)
    if a & (1 << 63):
        return ~(a ^ mask)
    return a
