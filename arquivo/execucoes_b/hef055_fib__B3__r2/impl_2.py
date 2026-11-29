def fib(n: int):
    """Return n-th Fibonacci number.
    >>> fib(10)
    55
    >>> fib(1)
    1
    >>> fib(8)
    21
    """
    # Estratégia diferente: exponenciação de matriz por quadrados sucessivos.
    # [[F(n+1), F(n)], [F(n), F(n-1)]] = [[1,1],[1,0]]^n

    def mat_mult(a, b):
        return (
            (a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3]),
            (a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3]),
        )

    def mat_pow(m, p):
        result = ((1, 0), (0, 1))
        flat = (m[0][0], m[0][1], m[1][0], m[1][1])
        base = flat
        res = (1, 0, 0, 1)
        while p > 0:
            if p & 1:
                res = (
                    res[0] * base[0] + res[1] * base[2],
                    res[0] * base[1] + res[1] * base[3],
                    res[2] * base[0] + res[3] * base[2],
                    res[2] * base[1] + res[3] * base[3],
                )
            base = (
                base[0] * base[0] + base[1] * base[2],
                base[0] * base[1] + base[1] * base[3],
                base[2] * base[0] + base[3] * base[2],
                base[2] * base[1] + base[3] * base[3],
            )
            p >>= 1
        return res

    if n == 0:
        return 0
    # M^n = [[F(n+1), F(n)], [F(n), F(n-1)]]; o elemento superior-direito é F(n)
    return mat_pow(((1, 1), (1, 0)), n)[1]
