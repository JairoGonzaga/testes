def modp(n: int, p: int):
    # Exponenciação por quadrados (square-and-multiply), tratando o expoente
    # bit a bit em vez de usar pow() diretamente.
    result = 1 % p
    base = 2 % p
    while n > 0:
        if n & 1:
            result = (result * base) % p
        base = (base * base) % p
        n >>= 1
    return result
