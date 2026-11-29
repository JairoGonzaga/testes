def find_max(words):
    # Estratégia alternativa: ordenar por uma chave composta em vez de iterar
    # e comparar manualmente. A chave é (-contagem_de_únicos, palavra), de modo
    # que o mínimo da ordenação é a palavra com mais caracteres únicos e, em
    # empate, a primeira em ordem lexicográfica.
    if not words:
        return ""
    return min(words, key=lambda w: (-len(set(w)), w))
