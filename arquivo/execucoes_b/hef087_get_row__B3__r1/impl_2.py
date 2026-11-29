def get_row(lst, x):
    # Estratégia alternativa: gerar todas as coordenadas com compreensão aninhada,
    # agrupar por linha e ordenar cada grupo pelas colunas em ordem decrescente.
    # Depois, concatenar os grupos na ordem crescente das linhas.
    indices = [
        (r, c)
        for r in range(len(lst))
        for c in range(len(lst[r]))
        if lst[r][c] == x
    ]
    # Agrupa por linha, preservando a ordem de linhas crescente
    linhas = sorted({r for r, _ in indices})
    resultado = []
    for r in linhas:
        colunas = sorted((c for rr, c in indices if rr == r), reverse=True)
        resultado.extend((r, c) for c in colunas)
    return resultado
