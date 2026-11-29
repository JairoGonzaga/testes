def find_max(words):
    # Estratégia diferente: ordenar por uma chave composta e pegar o primeiro.
    # Chave: (-quantidade de caracteres únicos, palavra), assim o menor valor
    # corresponde ao maior número de únicos e, em empate, à menor ordem lexicográfica.
    if not words:
        return ""
    best = min(words, key=lambda w: (-len(set(w)), w))
    return best
