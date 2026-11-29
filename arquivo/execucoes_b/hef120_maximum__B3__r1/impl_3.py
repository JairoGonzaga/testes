def maximum(arr, k):
    # Exemplo 1 (à mão): arr = [-3, -4, 5], k = 3
    #   ordenado: [-4, -3, 5]; maiores 3 = [-4, -3, 5] -> [-4, -3, 5] ✔
    # Exemplo 2 (à mão): arr = [4, -4, 4], k = 2
    #   ordenado: [-4, 4, 4]; maiores 2 = [4, 4] -> [4, 4] ✔
    # Exemplo 3 (à mão): arr = [-3, 2, 1, 2, -1, -2, 1], k = 1
    #   ordenado: [-3, -2, -1, 1, 1, 2, 2]; maiores 1 = [2] -> [2] ✔
    #
    # Caso k = 0: lista vazia, pela regra 0 <= k <= len(arr).
    if k == 0:
        return []
    return sorted(arr)[-k:]
