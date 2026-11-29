def get_positive(l: list):
    # Estratégia alternativa: filtrar por ordenação de sinal via redução funcional,
    # acumulando os positivos a partir do fim da lista e invertendo ao final.
    from functools import reduce

    def _accumulate(acc, x):
        # Mantém apenas valores estritamente positivos (0 e negativos são descartados)
        if x > 0:
            acc.append(x)
        return acc

    # Percorre de trás para frente preservando a ordem original após o reverse
    reversed_positives = reduce(_accumulate, reversed(l), [])
    return list(reversed(reversed_positives))
