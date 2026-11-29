def prod_signs(arr):
    # Abordagem alternativa: acumula em uma única passada usando
    # um par (soma_magnitudes, sinal_acumulado) em vez de computar
    # o produto dos sinais separadamente.
    if not arr:
        return None

    def _sinal(x):
        # Retorna 1, -1 ou 0 conforme o sinal de x
        return (x > 0) - (x < 0)

    soma_magnitudes, sinal_acumulado = 0, 1
    for x in arr:
        soma_magnitudes += abs(x)
        sinal_acumulado *= _sinal(x)

    return soma_magnitudes * sinal_acumulado
