def change_base(x: int, base: int):
    # Estratégia alternativa: construir os dígitos por subtração de potências
    # da base (em vez do método usual de divisões sucessivas com resto).
    # Base esperada: inteiro entre 2 e 9 (ver regra: bases menores que 10).
    if x == 0:
        return '0'

    # Encontra a maior potência de `base` que não excede x.
    power = 1
    while power * base <= x:
        power *= base

    digits = []
    remaining = x
    while power >= 1:
        # Quantas vezes a potência atual cabe no valor restante (dígito 0..base-1).
        count = remaining // power
        digits.append(str(count))
        remaining -= count * power
        power //= base

    return ''.join(digits)
