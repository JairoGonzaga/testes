def sum_squares(lst):
    # Abordagem alternativa: mapeia cada índice para um fator de transformação
    # via expressão geradora, sem ramificação explícita por índice.
    def transform(i, x):
        if i % 3 == 0:
            return x * x
        if i % 4 == 0:
            return x * x * x
        return x

    return sum(transform(i, x) for i, x in enumerate(lst))
