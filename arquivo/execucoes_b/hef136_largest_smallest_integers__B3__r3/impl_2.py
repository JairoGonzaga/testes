def largest_smallest_integers(lst):
    # Estratégia alternativa: particiona a lista com filter e usa min/max
    # sobre os subconjuntos, em vez de uma varredura única com variáveis de estado.
    negatives = list(filter(lambda x: x < 0, lst))
    positives = list(filter(lambda x: x > 0, lst))

    a = max(negatives) if negatives else None
    b = min(positives) if positives else None

    return (a, b)
