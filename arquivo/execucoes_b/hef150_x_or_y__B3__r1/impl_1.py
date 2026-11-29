def x_or_y(n, x, y):
    """Retorna x se n for primo; caso contrário, retorna y."""
    if n < 2:
        return y
    i = 2
    while i * i <= n:
        if n % i == 0:
            return y
        i += 1
    return x
