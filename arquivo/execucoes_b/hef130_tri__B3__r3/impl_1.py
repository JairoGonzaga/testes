def tri(n):
    """Retorna a lista dos primeiros n + 1 números da sequência Tribonacci,
    definida por:
        tri(1) = 3
        tri(n) = 1 + n / 2, se n é par
        tri(n) = tri(n - 1) + tri(n - 2) + tri(n + 1), se n é ímpar
    """
    if n == 0:
        return [1]

    # tri(n) para n ímpar depende de tri(n + 1), que é par e calculável diretamente.
    def termo_par(k):
        return 1 + k // 2

    result = [1]  # tri(0) = 1 (caso base implícito, conforme o exemplo tri(3) = [1, 3, 2, 8])
    values = {0: 1, 1: 3}

    for i in range(2, n + 1):
        if i % 2 == 0:
            values[i] = termo_par(i)
        else:
            values[i] = values[i - 1] + values[i - 2] + termo_par(i + 1)

    return [values[i] for i in range(n + 1)]
