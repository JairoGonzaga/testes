def _count_ones(n):
    # Conta os dígitos '1' na representação binária de n (n não negativo).
    return bin(n)[2:].count("1")


def _sort_key(n):
    # Chave composta: (quantidade de uns, valor decimal).
    return (_count_ones(n), n)


def sort_array(arr):
    # Retorna uma nova lista ordenada; a entrada não é modificada.
    return sorted(list(arr), key=_sort_key)
