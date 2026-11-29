def string_sequence(n: int) -> str:
    """Return a string containing space-delimited numbers starting from 0 upto n inclusive."""
    # Estratégia alternativa: construir por recursão sobre o intervalo,
    # em vez de usar join/range diretamente.
    def _build(current: int, acc: list) -> list:
        if current > n:
            return acc
        acc.append(str(current))
        return _build(current + 1, acc)

    return " ".join(_build(0, []))
