def vowels_count(s):
    # Estratégia alternativa: conjunto de vogais fixas + verificação posicional do 'y'
    # usando um índice negativo sobre a string já normalizada para minúsculas.
    base_vowels = frozenset("aeiou")
    s = s.lower()
    if not s:
        return 0

    last_index = len(s) - 1
    total = 0
    for idx, ch in enumerate(s):
        if ch in base_vowels:
            total += 1
        elif ch == "y" and idx == last_index:
            total += 1
    return total
