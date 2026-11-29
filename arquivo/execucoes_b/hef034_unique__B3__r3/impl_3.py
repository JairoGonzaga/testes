def unique(l: list):
    # Exemplos resolvidos à mão:
    # unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) -> únicos {5,3,2,9,0,123} -> ordenados [0, 2, 3, 5, 9, 123]
    # unique([])                             -> []
    # unique([1, 1, 1])                      -> [1]
    return sorted(set(l))
