def cycpattern_check(a, b):
    # Estratégia alternativa: em vez de gerar rotações explicitamente com fatiamento,
    # verificamos se b aparece como substring em a+a (que contém todas as rotações
    # de a), o que é o dual. Aqui aplicamos a ideia sobre b: consideramos todas as
    # rotações de b via deslocamento de índice módulo len(b) e buscamos cada uma em a.
    n = len(b)
    if n == 0:
        return True
    for shift in range(n):
        rotated = "".join(b[(shift + i) % n] for i in range(n))
        if rotated in a:
            return True
    return False
