def histogram(test):
    # Estratégia alternativa: ordenar as ocorrências e agrupar pelo maior valor,
    # em vez de rastrear um máximo corrente durante a contagem.
    if not isinstance(test, str):
        return {}

    tokens = test.split()
    if not tokens:
        return {}

    counts = {}
    for token in tokens:
        counts[token] = counts.get(token, 0) + 1

    ordered = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
    top_count = ordered[0][1]
    return {letter: n for letter, n in ordered if n == top_count}
