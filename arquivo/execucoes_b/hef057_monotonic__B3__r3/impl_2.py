def monotonic(l: list):
    # Estratégia alternativa: contar pares de vizinhos com sinal de diferença
    # em vez de comparar todos os elementos diretamente.
    # Uma lista é monótona se o conjunto de sinais das diferenças adjacentes
    # não contém simultaneamente +1 e -1 (ignorando zeros).
    signs = set()
    for i in range(len(l) - 1):
        a, b = l[i], l[i + 1]
        if a < b:
            signs.add(1)
        elif a > b:
            signs.add(-1)
        if len(signs) > 1:
            return False
    return True
