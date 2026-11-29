def triples_sum_to_zero(l: list):
    # Estratégia alternativa: contagem de frequências + pares complementares.
    # Para cada valor distinto x, procuramos y <= z tais que x + y + z == 0,
    # usando um Counter para garantir que os índices (posições distintas)
    # sejam respeitados: um mesmo valor só pode ser reutilizado se aparecer
    # novamente na lista na quantidade necessária.
    from collections import Counter

    counts = Counter(l)
    values = sorted(counts)

    for i, x in enumerate(values):
        # Quantas vezes x pode ser usado no trio
        for y_idx in range(i, len(values)):
            y = values[y_idx]
            z = -(x + y)
            if z < y or z not in counts:
                continue

            needed = Counter()
            needed[x] += 1
            needed[y] += 1
            needed[z] += 1

            # Verifica se a lista tem ocorrências suficientes de cada valor
            if all(counts[v] >= k for v, k in needed.items()):
                return True

    return False
