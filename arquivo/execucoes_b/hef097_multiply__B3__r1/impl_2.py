def multiply(a, b):
    # Estratégia alternativa: extrai o dígito das unidades via divmod
    # (em vez de usar abs(x) % 10), tratando sinal separadamente.
    def unit_digit(x):
        _, r = divmod(abs(x), 10)
        return r

    return unit_digit(a) * unit_digit(b)
