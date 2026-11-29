def fibfib(n: int):
    # Estratégia diferente do óbvio: exponenciação de matriz 3x3 (O(log n)),
    # em vez de programação dinâmica iterativa ou recursão com memoização.
    # Vetor de estado: [fibfib(k), fibfib(k+1), fibfib(k+2)], partindo de k=0.
    # Transição: [a, b, c] -> [b, c, a + b + c].

    def mat_mult(A, B):
        return [
            [sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)]
            for i in range(3)
        ]

    def mat_pow(M, p):
        result = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
        base = M
        while p > 0:
            if p & 1:
                result = mat_mult(result, base)
            base = mat_mult(base, base)
            p >>= 1
        return result

    # Matriz de transição T tal que estado_{k+1} = T * estado_k
    T = [
        [0, 1, 0],
        [0, 0, 1],
        [1, 1, 1],
    ]

    # Estado inicial: [fibfib(0), fibfib(1), fibfib(2)] = [0, 0, 1]
    if n == 0:
        return 0
    if n == 1:
        return 0
    if n == 2:
        return 1

    # Para n >= 3, elevamos T a (n - 2) e aplicamos ao estado inicial
    # para obter [fibfib(n-2), fibfib(n-1), fibfib(n)].
    P = mat_pow(T, n - 2)
    initial = [0, 0, 1]
    result_vec = [
        sum(P[i][j] * initial[j] for j in range(3))
        for i in range(3)
    ]
    return result_vec[2]
