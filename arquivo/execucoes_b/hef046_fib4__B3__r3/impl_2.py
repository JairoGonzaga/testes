def fib4(n: int):
    # Abordagem alternativa: matriz de transição 4x4 com exponenciação
    # por quadrados repetidos (O(log n)), sem recursão.
    # Estado: [f(k), f(k-1), f(k-2), f(k-3)]
    # Transição: f(k+1) = f(k) + f(k-1) + f(k-2) + f(k-3)
    if n == 0:
        return 0
    if n == 1:
        return 0
    if n == 2:
        return 2
    if n == 3:
        return 0

    def mat_mult(a, b):
        size = len(a)
        result = [[0] * size for _ in range(size)]
        for i in range(size):
            for k in range(size):
                if a[i][k] == 0:
                    continue
                for j in range(size):
                    result[i][j] += a[i][k] * b[k][j]
        return result

    def mat_pow(m, p):
        size = len(m)
        result = [[int(i == j) for j in range(size)] for i in range(size)]
        base = m
        while p > 0:
            if p & 1:
                result = mat_mult(result, base)
            base = mat_mult(base, base)
            p >>= 1
        return result

    transition = [
        [1, 1, 1, 1],
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
    ]
    # Estado inicial em k = 3: [f(3), f(2), f(1), f(0)] = [0, 2, 0, 0]
    state = [0, 2, 0, 0]
    powered = mat_pow(transition, n - 3)
    return sum(powered[0][j] * state[j] for j in range(4))
