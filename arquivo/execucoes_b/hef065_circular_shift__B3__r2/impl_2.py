def circular_shift(x, shift):
    # Estratégia: trabalhar com a string de dígitos como uma sequência cíclica,
    # usando deslocamento por fatiamento (rotação à direita), e tratar
    # shift > número de dígitos revertendo a string.
    digits = str(x)
    n = len(digits)
    if shift > n:
        return digits[::-1]
    if n == 0:
        return digits
    k = shift % n
    if k == 0:
        return digits
    return digits[-k:] + digits[:-k]
