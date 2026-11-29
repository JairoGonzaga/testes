def sort_array(array):
    # Estratégia alternativa: ordenação por chave composta com um sinal
    # multiplicativo, em vez de usar o argumento `reverse` diretamente.
    # Uma cópia é criada para não alterar a entrada.
    copia = list(array)
    if not copia:
        return []

    soma_extremos = copia[0] + copia[-1]
    # Soma ímpar -> crescente (sinal +1); soma par -> decrescente (sinal -1).
    sinal = 1 if soma_extremos % 2 == 1 else -1

    return sorted(copia, key=lambda x: sinal * x)
