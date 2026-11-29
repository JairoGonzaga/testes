def _presence_mask(s: str) -> frozenset:
    # Constrói uma máscara de presença por varredura manual, sem usar set().
    seen = {}
    for ch in s:
        if ch not in seen:
            seen[ch] = True
    return tuple(sorted(seen.keys()))


def same_chars(s0: str, s1: str):
    # Compara as máscaras de presença: duas palavras têm os mesmos caracteres
    # se e somente se o conjunto de caracteres distintos for idêntico.
    return _presence_mask(s0) == _presence_mask(s1)
