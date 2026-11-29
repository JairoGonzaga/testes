def prod_signs(arr):
    # Estratégia alternativa: tratar o produto dos sinais como paridade de
    # negativos e a presença de zero como anulação, em vez de multiplicar sinais.
    if not arr:
        return None

    # Soma das magnitudes via mapeamento funcional sobre os elementos.
    total_magnitude = sum(map(abs, arr))

    # Se houver algum zero, o produto dos sinais é 0 e o resultado é 0.
    if any(x == 0 for x in arr):
        return 0

    # Sem zeros: o produto dos sinais é -1 se houver número ímpar de negativos,
    # caso contrário +1. Calculado pela paridade da contagem de negativos.
    negatives = sum(1 for x in arr if x < 0)
    sign_product = -1 if negatives % 2 else 1

    return total_magnitude * sign_product
