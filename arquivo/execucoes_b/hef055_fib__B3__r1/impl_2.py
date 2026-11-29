def fib(n: int):
    """Return n-th Fibonacci number.
    >>> fib(10)
    55
    >>> fib(1)
    1
    >>> fib(8)
    21
    """
    # Estratégia alternativa: exponenciação de matriz por quadrados sucessivos.
    # [[F(k+1), F(k)], [F(k), F(k-1)]] = [[1,1],[1,0]]^k

    def _mat_mult(a, b):
        return (
            (a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3]),
            (a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3]),
        )

    def _mat_pow(base, exp):
        result = ((1, 0), (0, 1))
        flat = (base[0][0], base[0][1], base[1][0], base[1][1])
        acc = (1, 0, 0, 1)
        while exp > 0:
            if exp & 1:
                acc = (
                    acc[0] * flat[0] + acc[1] * flat[2],
                    acc[0] * flat[1] + acc[1] * flat[3],
                    acc[2] * flat[0] + acc[3] * flat[2],
                    acc[2] * flat[1] + acc[3] * flat[3],
                )
            flat = (
                flat[0] * flat[0] + flat[1] * flat[2],
                flat[0] * flat[1] + flat[1] * flat[3],
                flat[2] * flat[0] + flat[3] * flat[2],
                flat[2] * flat[1] + flat[3] * flat[3],
            )
            exp >>= 1
        return acc

    if n <= 0:
        return 0
    # M^n = [[F(n+1), F(n)], [F(n), F(n-1)]]; F(n) é o elemento (0,1)
    m = _mat_pow(((1, 1), (1, 0)), n)
    return m[1]
