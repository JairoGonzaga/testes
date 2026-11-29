def eat(number, need, remaining):
    # Estratégia alternativa: decompor em "quanto falta" e "quanto é possível",
    # usando min/max em vez de um if/else direto.
    def _missing(need, number):
        return max(need - number, 0)

    def _available(remaining):
        return max(remaining, 0)

    missing = _missing(need, number)
    consumed = min(missing, _available(remaining))
    total = number + consumed
    left = remaining - consumed
    return [total, left]
