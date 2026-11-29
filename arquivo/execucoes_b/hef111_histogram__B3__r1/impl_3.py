def histogram(test):
    # Exemplos resolvidos à mão:
    # 'a b c'     -> contagens a:1, b:1, c:1; máximo = 1 -> {'a': 1, 'b': 1, 'c': 1}
    # 'a b b a'   -> contagens a:2, b:2; máximo = 2 -> {'a': 2, 'b': 2}
    # 'b b b b a' -> contagens b:4, a:1; máximo = 4 -> {'b': 4}
    # '' (vazio)  -> sem letras -> {}

    if not test or not test.strip():
        return {}

    counts = {}
    for letter in test.split():
        counts[letter] = counts.get(letter, 0) + 1

    max_count = max(counts.values())
    return {letter: count for letter, count in counts.items() if count == max_count}
