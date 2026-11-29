def get_row(lst, x):
    # Estratégia alternativa: primeiro ordena as linhas por índice e, em seguida,
    # agrupa por linha usando uma ordenação estável por coluna decrescente.
    # Cada linha é processada individualmente; as coordenadas são produzidas
    # como lista de tuplas (linha, coluna).

    def _coords_of_row(row_index, row):
        # Colunas (índices) cujo valor é x, em ordem decrescente de coluna.
        cols = [c for c in range(len(row)) if row[c] == x]
        cols.sort(reverse=True)
        return [(row_index, c) for c in cols]

    result = []
    # enumerate já garante ordem crescente de linha (0, 1, 2, ...).
    for r_index, row in enumerate(lst):
        result.extend(_coords_of_row(r_index, row))
    return result
