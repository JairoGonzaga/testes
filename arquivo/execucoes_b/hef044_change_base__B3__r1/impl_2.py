def change_base(x: int, base: int):
    # Estratégia alternativa: construir os dígitos por subtração de potências
    # da base (em vez do método clássico de divisões sucessivas).
    # Base é menor que 10, então cada dígito é um caractere '0'..'9'.
    if x == 0:
        return '0'

    # Encontra a maior potência de base que não excede x.
    power = 1
    while power * base <= x:
        power *= base

    digits = []
    while power >= 1:
        # Quantas vezes 'power' cabe no valor restante (dígito atual, 0..base-1).
        digit = x // power
        digits.append(str(digit))
        x -= digit * power
        power //= base

    return ''.join(digits)
