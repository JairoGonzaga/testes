def circular_shift(x, shift):
    # Estratégia alternativa: trabalhar com a string de dígitos como uma
    # sequência circular e usar fatiamento, em vez de aritmética com divisões.
    digits = str(abs(x))
    n = len(digits)

    # Se o deslocamento excede a quantidade de dígitos, retorna os dígitos invertidos.
    if shift > n:
        return digits[::-1]

    # Deslocamento circular à direita: o sufixo de tamanho `shift` passa à frente.
    k = shift % n if n else 0
    if k == 0:
        return digits
    return digits[n - k:] + digits[:n - k]
