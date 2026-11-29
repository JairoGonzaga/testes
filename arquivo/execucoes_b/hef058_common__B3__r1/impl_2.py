def common(l1: list, l2: list):
    # Estratégia alternativa: interseção via conjunto de l2 e
    # reconstrução ordenada de elementos únicos de l1.
    membros_l2 = set(l2)
    vistos = set()
    resultado = []
    for x in l1:
        if x in membros_l2 and x not in vistos:
            vistos.add(x)
            resultado.append(x)
    resultado.sort()
    return resultado
