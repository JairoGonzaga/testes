def x_or_y(n, x, y):
    """Retorna x se n for primo, caso contrário retorna y."""
    if not isinstance(n, int) or n < 2:
        return y

    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return y
        divisor += 1
    return x
