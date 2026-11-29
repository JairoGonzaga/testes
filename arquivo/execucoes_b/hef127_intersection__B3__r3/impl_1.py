def intersection(interval1, interval2):
    start1, end1 = interval1
    start2, end2 = interval2

    # Interseção de intervalos fechados: [max(starts), min(ends)]
    inter_start = max(start1, start2)
    inter_end = min(end1, end2)

    # Sem interseção
    if inter_start > inter_end:
        return "NO"

    # Comprimento da interseção (número de inteiros, conforme os exemplos)
    length = inter_end - inter_start

    if length < 2:
        return "NO"

    # Verifica se o comprimento é primo
    for divisor in range(2, int(length ** 0.5) + 1):
        if length % divisor == 0:
            return "NO"
    return "YES"
