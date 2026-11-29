def tri(n):
    """Retorna a lista [tri(0), tri(1), ..., tri(n)] da sequência de Tribonacci."""
    memo = {}

    def t(k):
        if k in memo:
            return memo[k]
        if k == 0:
            # tri(0) é par: 1 + 0/2
            val = 1
        elif k == 1:
            val = 3
        elif k % 2 == 0:
            val = 1 + k // 2
        else:
            # k ímpar: tri(k-1) + tri(k-2) + tri(k+1)
            val = t(k - 1) + t(k - 2) + t(k + 1)
        memo[k] = val
        return val

    return [t(k) for k in range(n + 1)]
