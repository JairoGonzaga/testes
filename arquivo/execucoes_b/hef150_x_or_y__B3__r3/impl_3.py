def x_or_y(n, x, y):
    # Exemplos resolvidos à mão:
    # x_or_y(7, 34, 12):  7 é primo  -> retorna x = 34
    # x_or_y(15, 8, 5):   15 = 3*5, não primo -> retorna y = 5
    # x_or_y(2, 'a', 'b'): 2 é primo -> retorna x = 'a'
    # x_or_y(1, 10, 20):  1 não é primo -> retorna y = 20

    if n < 2:
        return y
    if n < 4:
        return x
    if n % 2 == 0:
        return y
    i = 3
    while i * i <= n:
        if n % i == 0:
            return y
        i += 2
    return x
