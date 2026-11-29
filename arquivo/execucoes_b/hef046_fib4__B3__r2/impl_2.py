def fib4(n: int):
    # Estratégia diferente do óbvio: matriz de transição 4x4 com exponenciação
    # por quadrados repetidos (O(log n)), em vez de iteração linear.
    # Estado: [f(k), f(k-1), f(k-2), f(k-3)]; avança com a matriz M.
    if n == 0:
        return 0
    if n == 1:
        return 0
    if n == 2:
        return 2
    if n == 3:
        return 0

    def mat_mul(a, b):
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
                result = mat_mul(result, base)
            base = mat_mul(base, base)
            p >>= 1
        return result

    # f(k+1) = f(k) + f(k-1) + f(k-2) + f(k-3)
    M = [
        [1, 1, 1, 1],
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
    ]
    # Vetor inicial no índice 3: [f(3), f(2), f(1), f(0)] = [0, 2, 0, 0]
    P = mat_pow(M, n - 3)
    v = [0, 2, 0, 0]
    return sum(P[0][j] * v[j] for j in range(4))
