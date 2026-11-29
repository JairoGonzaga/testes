def circular_shift(x, shift):
    # Estratégia alternativa: trabalhar com a string de dígitos e
    # rotacionar via fatiamento, em vez de aritmética com inteiros.
    digits = str(abs(x))
    n = len(digits)
    if shift > n:
        return digits[::-1]
    k = shift % n if n else 0
    if k == 0:
        return digits
    return digits[-k:] + digits[:-k]
