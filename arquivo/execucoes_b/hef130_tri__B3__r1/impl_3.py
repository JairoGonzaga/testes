def tri(n):
    # Calcula um termo de índice par diretamente pela fórmula.
    def _even(k):
        return 1 + k // 2

    # Calcula tri(k) para qualquer k >= 0 (k ímpar usa tri(k-1), tri(k-2), tri(k+1)).
    def _term(k, cache):
        if k in cache:
            return cache[k]
        if k == 1:
            val = 3
        elif k % 2 == 0:
            val = _even(k)
        else:
            val = _term(k - 1, cache) + _term(k - 2, cache) + _even(k + 1)
        cache[k] = val
        return val

    if n < 0:
        return []
    cache = {}
    return [1] + [_term(k, cache) for k in range(1, n + 1)]
