def sum_squares(lst):
    # Abordagem alternativa: mapeia cada índice para um fator via
    # uma função de transformação aplicada apenas quando necessário,
    # e acumula a soma com reduce-style sobre enumerate.
    def transform(index, value):
        if index % 3 == 0:
            return value * value
        if index % 4 == 0:
            return value * value * value
        return value

    total = 0
    for pair in enumerate(lst):
        index, value = pair
        total += transform(index, value)
    return total
