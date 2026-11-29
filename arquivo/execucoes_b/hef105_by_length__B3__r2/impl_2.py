def by_length(arr):
    # Estratégia alternativa: contagem por bucket (counting sort) em vez de sorted().
    # Mapeia dígitos 1..9 para seus nomes; ignora qualquer outro valor.
    names = ("One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine")

    # Conta ocorrências de cada dígito válido (1 a 9)
    counts = [0] * 10
    for value in arr:
        if isinstance(value, int) and not isinstance(value, bool) and 1 <= value <= 9:
            counts[value] += 1

    # Percorre os buckets de 9 até 1: equivale a ordenar e depois inverter
    result = []
    for digit in range(9, 0, -1):
        result.extend([names[digit - 1]] * counts[digit])

    return result
