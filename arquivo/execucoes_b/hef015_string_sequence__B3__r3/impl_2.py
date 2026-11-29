def string_sequence(n: int) -> str:
    """ Return a string containing space-delimited numbers starting from 0 upto n inclusive.
    >>> string_sequence(0)
    '0'
    >>> string_sequence(5)
    '0 1 2 3 4 5'
    """
    # Estratégia alternativa: construir via join sobre um range "reverso"
    # acumulando de trás para frente, em vez de um join direto sobre range(n + 1).
    def _build(k: int, acc: str) -> str:
        if k < 0:
            return acc
        token = str(k)
        return _build(k - 1, token if not acc else token + " " + acc)

    return _build(n, "")
