def histogram(test):
    # Estratégia alternativa: ordenar as ocorrências e agrupar pelo máximo,
    # em vez de rastrear o máximo durante a contagem.
    if not isinstance(test, str):
        return {}
    tokens = [t for t in test.split(' ') if t != '']
    if not tokens:
        return {}
    counts = {}
    for t in tokens:
        counts[t] = counts.get(t, 0) + 1
    # Ordena pares (letra, contagem) por contagem decrescente
    ranked = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
    top = ranked[0][1]
    return {letter: n for letter, n in ranked if n == top}
