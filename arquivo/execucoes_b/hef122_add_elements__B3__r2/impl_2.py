def add_elements(arr, k):
    # Estratégia alternativa: filtrar primeiro os primeiros k elementos
    # e reduzir com uma soma acumulada via functools.reduce, verificando
    # "no máximo dois dígitos" pela magnitude (abs(x) < 100).
    from functools import reduce

    def has_at_most_two_digits(x):
        return abs(x) < 100

    prefix = arr[:k]
    selected = [x for x in prefix if has_at_most_two_digits(x)]
    return reduce(lambda acc, x: acc + x, selected, 0)
