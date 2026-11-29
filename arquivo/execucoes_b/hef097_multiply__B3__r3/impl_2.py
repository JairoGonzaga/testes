def multiply(a, b):
    # Estratégia alternativa: obter o dígito das unidades via string
    # (em vez de a % 10), tratando o sinal pelo valor absoluto.
    def unit_digit(n):
        return int(str(abs(n))[-1])

    return unit_digit(a) * unit_digit(b)
