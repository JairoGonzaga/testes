def find_max(words):
    # Estratégia alternativa: uma única chave de ordenação composta.
    # Maximizar (contagem de caracteres únicos) e, em empate, minimizar a
    # palavra lexicograficamente. Usamos ordenação por tupla (-unicos, palavra).
    if not words:
        return ""
    return min(words, key=lambda w: (-len(set(w)), w))
