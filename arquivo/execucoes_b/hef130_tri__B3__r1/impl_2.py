def tri(n):
    # Estratégia alternativa: gerar a sequência de forma iterativa,
    # resolvendo a recorrência para termos ímpares a partir do termo seguinte
    # (tri(n+1) é sempre par, pois n+1 é par quando n é ímpar).
    # Valores pares são calculados diretamente pela fórmula 1 + n/2.

    def par(k):
        # tri(k) para k par: 1 + k/2 (k/2 inteiro, pois k é par)
        return 1 + k // 2

    if n == 0:
        return [1]

    # Valores conhecidos
    valores = {0: 1, 1: 3}

    # Preenche de 2 até n+1 (inclusive) usando as regras
    # Para índices pares: fórmula direta.
    # Para índices ímpares k (k < n+1): tri(k) = tri(k-1) + tri(k-2) + tri(k+1),
    # onde tri(k+1) é par e calculado diretamente.
    for k in range(2, n + 1):
        if k % 2 == 0:
            valores[k] = par(k)
        else:
            valores[k] = valores[k - 1] + valores[k - 2] + par(k + 1)

    return [valores[i] for i in range(n + 1)]
