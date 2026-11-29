def maximum(arr, k):
    # Exemplos resolvidos à mão:
    # 1) arr = [-3, -4, 5], k = 3 -> ordenado: [-4, -3, 5]; top-3 = todos -> [-4, -3, 5]
    # 2) arr = [4, -4, 4], k = 2 -> ordenado: [-4, 4, 4]; maiores 2 = [4, 4] -> [4, 4]
    # 3) arr = [-3, 2, 1, 2, -1, -2, 1], k = 1 -> maior valor = 2 -> [2]
    # Caso k = 0 -> []
    if k == 0:
        return []
    return sorted(sorted(arr)[-k:])
