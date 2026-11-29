def multiply(a, b):
    # Estratégia alternativa: extrair o dígito das unidades via string,
    # tratando o sinal separadamente. Usa o valor absoluto e converte
    # de volta para inteiro, de modo que o sinal não afete o resultado.
    def unit_digit(n):
        return int(str(abs(n))[-1])

    return unit_digit(a) * unit_digit(b)
