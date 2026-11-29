def vowels_count(s):
    # Estratégia alternativa: conjunto de vogais fixas + verificação posicional do 'y'
    # via fatiamento do último caractere, em vez de um loop com contador.
    fixed = frozenset("aeiou")
    if not s:
        return 0
    last = s[-1].lower()
    # Conta as vogais fixas em toda a string (case-insensitive)
    total = sum(1 for ch in s.lower() if ch in fixed)
    # 'y' só conta quando está na última posição da palavra
    if last == "y":
        total += 1
    return total
