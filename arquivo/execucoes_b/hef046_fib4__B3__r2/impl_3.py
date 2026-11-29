def fib4(n: int):
    # Exemplos resolvidos à mão:
    # fib4(0) = 0, fib4(1) = 0, fib4(2) = 2, fib4(3) = 0
    # fib4(4) = fib4(3) + fib4(2) + fib4(1) + fib4(0) = 0 + 2 + 0 + 0 = 2
    # fib4(5) = fib4(4) + fib4(3) + fib4(2) + fib4(1) = 2 + 0 + 2 + 0 = 4
    # fib4(6) = fib4(5) + fib4(4) + fib4(3) + fib4(2) = 4 + 2 + 0 + 2 = 8
    # fib4(7) = fib4(6) + fib4(5) + fib4(4) + fib4(3) = 8 + 4 + 2 + 0 = 14

    base = (0, 0, 2, 0)
    if n < 4:
        return base[n]

    a, b, c, d = base  # a=fib4(n-4), b=fib4(n-3), c=fib4(n-2), d=fib4(n-1)
    for _ in range(4, n + 1):
        a, b, c, d = b, c, d, a + b + c + d
    return d
