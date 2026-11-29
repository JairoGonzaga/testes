def fibfib(n: int):
    # Estratégia diferente do óbvio: exponenciação de matriz 3x3 em O(log n).
    # Vetor de estado [F(k), F(k-1), F(k-2)] com F(0)=0, F(1)=0, F(2)=1.
    # Para k=2: [F(2), F(1), F(0)] = [1, 0, 0]. Aplicando M n-2 vezes chegamos em [F(n), F(n-1), F(n-2)].
    # M = [[1,1,1],[1,0,0],[0,1,0]] satisfaz F(k+1)=F(k)+F(k-1)+F(k-2).

    if n == 0 or n == 1:
        return 0
    if n == 2:
        return 1

    def mat_mult(a, b):
        return [
            [sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)]
            for i in range(3)
        ]

    def mat_pow(m, p):
        result = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
        base = m
        while p > 0:
            if p & 1:
                result = mat_mult(result, base)
            base = mat_mult(base, base)
            p >>= 1
        return result

    M = [[1, 1, 1], [1, 0, 0], [0, 1, 0]]
    P = mat_pow(M, n - 2)
    # Primeira linha de P * [F(2), F(1), F(0)] = [1, 0, 0] -> P[0][0]
    return P[0][0]
