def will_it_fly(q, w):
    # Estratégia alternativa: comparar a lista com seu reverso via
    # índices pareados (em vez de q == q[::-1]) e acumular a soma
    # com redução funcional.
    def _is_balanced(seq):
        n = len(seq)
        return all(seq[i] == seq[n - 1 - i] for i in range(n // 2))

    def _total(seq):
        return sum(seq, 0)

    return _is_balanced(q) and _total(q) <= w
