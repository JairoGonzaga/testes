def by_length(arr):
    # Estratégia alternativa: contagem por bucket (counting sort) em vez de sorted().
    # Consideramos apenas inteiros entre 1 e 9 inclusive; os demais são ignorados.
    names = ["One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]

    buckets = [0] * 10  # índices 1..9 são usados
    for value in arr:
        if isinstance(value, int) and not isinstance(value, bool) and 1 <= value <= 9:
            buckets[value] += 1

    # Ordem decrescente: percorre do maior dígito ao menor, o que equivale a
    # ordenar ascendentemente e depois inverter.
    result = []
    for digit in range(9, 0, -1):
        result.extend([names[digit - 1]] * buckets[digit])
    return result
