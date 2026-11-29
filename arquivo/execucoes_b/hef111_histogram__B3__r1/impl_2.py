def histogram(test):
    # Estratégia alternativa: ordenar as ocorrências e agrupar pelo maior valor,
    # em vez de rastrear o máximo durante a contagem.
    if not isinstance(test, str):
        return {}

    tokens = test.split()
    if not tokens:
        return {}

    counts = {}
    for token in tokens:
        counts[token] = counts.get(token, 0) + 1

    # Ordena pares (contagem, letra) em ordem decrescente de contagem
    ranked = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
    top_count = ranked[0][1]

    return {letter: n for letter, n in ranked if n == top_count}
