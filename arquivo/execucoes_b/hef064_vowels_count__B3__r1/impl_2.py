def vowels_count(s):
    # Estratégia alternativa: usar um conjunto de vogais fixas e, para o 'y',
    # verificar se ele é o último caractere da palavra.
    base_vowels = {'a', 'e', 'i', 'o', 'u'}
    lowered = s.lower()
    count = sum(1 for ch in lowered if ch in base_vowels)
    if lowered.endswith('y'):
        count += 1
    return count
