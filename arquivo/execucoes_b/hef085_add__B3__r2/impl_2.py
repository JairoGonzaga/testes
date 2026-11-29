def add(lst):
    # Estratégia alternativa: usar enumerate para pares (índice, valor),
    # filtrar índices ímpares e valores pares, e somar via reduce-like fold.
    def _is_even(n):
        return n % 2 == 0

    def _is_odd_index(i):
        return i % 2 == 1

    selected = (v for i, v in enumerate(lst) if _is_odd_index(i) and _is_even(v))
    total = 0
    for v in selected:
        total += v
    return total
