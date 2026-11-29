def triples_sum_to_zero(l: list):
    # Estratégia alternativa: contagem de frequências + soma de pares.
    # Para cada valor distinto v e cada par de valores distintos (a, b) com a < b,
    # verificamos se existe um terceiro elemento -(a+b) disponível nas contagens,
    # respeitando que um mesmo valor só pode ser usado quantas vezes aparece na lista.
    from collections import Counter

    counts = Counter(l)
    values = sorted(counts)

    def available(needed: dict) -> bool:
        return all(counts[v] >= k for v, k in needed.items())

    n = len(values)
    for i in range(n):
        a = values[i]
        for j in range(i, n):
            b = values[j]
            c = -(a + b)
            if c < b:
                # garante a <= b <= c para evitar repetir combinações
                continue
            needed = {}
            for v in (a, b, c):
                needed[v] = needed.get(v, 0) + 1
            if available(needed):
                return True
    return False
