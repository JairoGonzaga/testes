def tri(n):
    # Estratégia alternativa: caso-base explícito + recorrência por "passo de avanço",
    # com tratamento de tri(n+1) via cálculo recursivo sob demanda para ímpares.
    # Para ímpar n: tri(n) = tri(n-1) + tri(n-2) + tri(n+1), e tri(n+1) é par,
    # logo tri(n+1) = 1 + (n+1)/2 é calculado diretamente (sem recursão).
    # Assim evitamos a dependência circular e a recursão profunda.

    def even_value(k):
        # tri(k) para k par
        return 1 + k // 2

    def value(k, memo):
        if k in memo:
            return memo[k]
        if k == 0:
            # Sequência começa em tri(0) = 1 (ver exemplo: tri(3) = [1, 3, 2, 8])
            res = 1
        elif k == 1:
            res = 3
        elif k % 2 == 0:
            res = even_value(k)
        else:
            # k ímpar >= 3: tri(k+1) é par e calculado diretamente
            res = value(k - 1, memo) + value(k - 2, memo) + even_value(k + 1)
        memo[k] = res
        return res

    if n < 0:
        return []
    memo = {}
    return [value(k, memo) for k in range(n + 1)]
