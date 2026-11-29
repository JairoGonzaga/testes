def cycpattern_check(a, b):
    # Estratégia alternativa: em vez de gerar as rotações explicitamente com
    # fatiamento, usamos a técnica de "string duplicada": uma rotação de b é
    # uma substring de b+b de comprimento len(b). Verificamos cada janela
    # de tamanho len(b) em b+b e procuramos essa janela em a.
    n = len(b)
    if n == 0:
        return True
    doubled = b + b
    for start in range(n):
        rotation = doubled[start:start + n]
        if rotation in a:
            return True
    return False
