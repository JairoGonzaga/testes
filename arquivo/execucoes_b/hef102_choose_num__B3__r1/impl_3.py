def choose_num(x, y):
    # Exemplos resolvidos à mão:
    # choose_num(12, 15): intervalo [12, 15] -> pares: 12, 14. Maior par = 14.
    # choose_num(13, 12): x > y, intervalo vazio -> -1.
    # choose_num(5, 5): intervalo [5, 5] -> 5 é ímpar -> -1.
    if x > y:
        return -1
    if y % 2 == 0:
        return y
    if y - 1 >= x:
        return y - 1
    return -1
