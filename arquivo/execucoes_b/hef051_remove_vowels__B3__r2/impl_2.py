def remove_vowels(text):
    # Abordagem alternativa: filtrar por conjunto de exclusão em vez de
    # iterar com str.replace ou regex. Comparação case-insensitive pelas
    # vogais a, e, i, o, u (maiúsculas e minúscias), preservando todos os
    # outros caracteres, inclusive quebras de linha e consoantes maiúsculas.
    excluded = frozenset("aeiouAEIOU")
    return "".join(ch for ch in text if ch not in excluded)
