def sum_squares(lst):
    # Abordagem alternativa: mapeia cada índice para uma "transformação" via
    # classificação por resto da divisão, em vez de um if/elif direto.
    def _transform(index, value):
        # Regra: índice múltiplo de 3 -> eleva ao quadrado (tem precedência).
        if index % 3 == 0:
            return value * value
        # Regra: índice múltiplo de 4 e não de 3 -> eleva ao cubo.
        if index % 4 == 0:
            return value ** 3
        # Demais índices permanecem inalterados.
        return value

    # Soma acumulada das entradas transformadas; lista vazia resulta em 0.
    total = 0
    for idx, val in enumerate(lst):
        total += _transform(idx, val)
    return total
