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
    # [[F(k+1), F(k)], [F(k), F(k-1)]] = [[1,1],[1,0]]^k

    def mat_mult(a, b):
        return (
            (a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3]),
            (a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3]),
        )

    def mat_pow(base, exp):
        result = ((1, 0), (0, 1))
        flat_base = (base[0][0], base[0][1], base[1][0], base[1][1])
        flat_res = (1, 0, 0, 1)
        while exp > 0:
            if exp & 1:
                flat_res = (
                    flat_res[0] * flat_base[0] + flat_res[1] * flat_base[2],
                    flat_res[0] * flat_base[1] + flat_res[1] * flat_base[3],
                    flat_res[2] * flat_base[0] + flat_res[3] * flat_base[2],
                    flat_res[2] * flat_base[1] + flat_res[3] * flat_base[3],
                )
            flat_base = (
                flat_base[0] * flat_base[0] + flat_base[1] * flat_base[2],
                flat_base[0] * flat_base[1] + flat_base[1] * flat_base[3],
                flat_base[2] * flat_base[0] + flat_base[3] * flat_base[2],
                flat_base[2] * flat_base[1] + flat_base[3] * flat_base[3],
            )
            exp >>= 1
        return flat_res

    if n <= 0:
        return 0
    # Matriz Q = [[1,1],[1,0]]; Q^n = [[F(n+1), F(n)], [F(n), F(n-1)]]
    q_n = mat_pow(((1, 1), (1, 0)), n)
    return q_n[1]
