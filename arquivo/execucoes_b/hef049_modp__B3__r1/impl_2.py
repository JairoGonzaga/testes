def modp(n: int, p: int):
    # Exponenciação por quadrados (binary exponentiation), com redução módulo p
    # a cada passo para evitar números grandes. Para n = 0 o resultado é 1 % p,
    # o que cobre o caso p = 1 (resultado 0).
    result = 1 % p
    base = 2 % p
    while n > 0:
        if n & 1:
            result = (result * base) % p
        base = (base * base) % p
        n >>= 1
    return result
