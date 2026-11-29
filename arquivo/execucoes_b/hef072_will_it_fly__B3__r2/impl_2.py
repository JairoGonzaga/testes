def will_it_fly(q, w):
    # Estratégia alternativa: comparar a lista com seu reverso via pares
    # simétricos (i, n-1-i), em vez de usar q == q[::-1].
    def _is_palindrome(seq):
        n = len(seq)
        for i in range(n // 2):
            if seq[i] != seq[n - 1 - i]:
                return False
        return True

    # Soma acumulada por redução manual, sem usar sum().
    def _total(seq):
        acc = 0
        for value in seq:
            acc += value
        return acc

    return _is_palindrome(q) and _total(q) <= w
