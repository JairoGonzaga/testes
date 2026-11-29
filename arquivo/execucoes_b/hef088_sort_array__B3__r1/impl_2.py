def sort_array(array):
    # Estratégia alternativa: ordenação por chave composta (negação condicional)
    # em vez de usar sorted(..., reverse=...) diretamente.
    # Trabalha sobre uma cópia, então a entrada nunca é modificada.
    if len(array) == 0:
        return []

    total = array[0] + array[-1]
    descending = total % 2 == 0  # soma par => descendente, ímpar => ascendente

    # Constrói a chave: se descendente, negamos cada valor para inverter a ordem.
    sign = -1 if descending else 1
    keyed = [(sign * value, value) for value in array]
    keyed.sort(key=lambda pair: pair[0])
    return [value for _, value in keyed]
