def tri(n):
    # Estratégia alternativa: pré-calcula o valor de tri(k) para cada índice
    # usando uma função auxiliar recursiva com memoização, em vez de um laço
    # iterativo de construção da lista.

    def _valor(k, memo):
        # tri(1) = 3 (regra base)
        if k == 1:
            return 3
        # tri(k) para k par: 1 + k / 2
        if k % 2 == 0:
            return 1 + k // 2
        # tri(k) para k ímpar: tri(k-1) + tri(k-2) + tri(k+1)
        # Como tri(k+1) é par, não recai em recursão circular.
        if k in memo:
            return memo[k]
        resultado = _valor(k - 1, memo) + _valor(k - 2, memo) + _valor(k + 1, memo)
        memo[k] = resultado
        return resultado

    # Caso n = 0: a sequência de n + 1 = 1 termo contém apenas tri(0).
    # Pela definição, tri(0) não é dado explicitamente; como n é par, aplica-se
    # a regra de paridade: 1 + 0 / 2 = 1.
    memo = {}
    return [1 if k == 0 else _valor(k, memo) for k in range(n + 1)]
