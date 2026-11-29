def fib4(n: int):
    # Estratégia alternativa: matriz de transição 4x4 com exponenciação por
    # quadrados (O(log n)), em vez de iteração linear com janela deslizante.
    # Vetor de estado: [F(k), F(k-1), F(k-2), F(k-3)] com F(0)=0, F(1)=0, F(2)=2, F(3)=0.
    # Para k >= 4, F(k) = F(k-1) + F(k-2) + F(k-3) + F(k-4).

    def mat_mult(a, b):
        size = len(a)
        result = [[0] * size for _ in range(size)]
        for i in range(size):
            for k in range(size):
                if a[i][k] == 0:
                    continue
                aik = a[i][k]
                for j in range(size):
                    result[i][j] += aik * b[k][j]
        return result

    def mat_pow(m, power):
        size = len(m)
        result = [[int(i == j) for j in range(size)] for i in range(size)]
        base = m
        while power > 0:
            if power & 1:
                result = mat_mult(result, base)
            base = mat_mult(base, base)
            power >>= 1
        return result

    if n == 0:
        return 0
    if n == 1:
        return 0
    if n == 2:
        return 2
    if n == 3:
        return 0

    # Matriz de transição: novo F(k) = F(k-1)+F(k-2)+F(k-3)+F(k-4)
    transition = [
        [1, 1, 1, 1],
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
    ]
    # Estado inicial no índice 3: [F(3), F(2), F(1), F(0)] = [0, 2, 0, 0]
    state = [0, 2, 0, 0]
    powered = mat_pow(transition, n - 3)
    # F(n) é a primeira componente de powered * state
    return sum(powered[0][j] * state[j] for j in range(4))
