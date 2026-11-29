def fibfib(n: int):
    # Estratégia diferente do óbvio: exponenciação de matriz 3x3 (O(log n)),
    # em vez de programação dinâmica iterativa ou recursão com memoização.
    # Vetor de estado: [fibfib(k), fibfib(k+1), fibfib(k+2)]
    # Com fibfib(0)=0, fibfib(1)=0, fibfib(2)=1.

    def mat_mult(a, b):
        return [
            [sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)]
            for i in range(3)
        ]

    def mat_pow(m, p):
        result = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
        while p > 0:
            if p & 1:
                result = mat_mult(result, m)
            m = mat_mult(m, m)
            p >>= 1
        return result

    if n == 0:
        return 0
    if n == 1:
        return 0
    if n == 2:
        return 1

    # Transição: [f(k+1), f(k+2), f(k+3)] = M * [f(k), f(k+1), f(k+2)]
    # f(k+3) = f(k+2) + f(k+1) + f(k)
    M = [
        [0, 1, 0],
        [0, 0, 1],
        [1, 1, 1],
    ]
    P = mat_pow(M, n - 2)
    # Estado inicial em k=0: [f(0), f(1), f(2)] = [0, 0, 1]; após n-2 passos, [f(n-2), f(n-1), f(n)]
    return P[2][2]
