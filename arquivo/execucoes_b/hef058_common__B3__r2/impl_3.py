def common(l1: list, l2: list):
    # Exemplo 1 (à mão): l1=[5,3,2,8], l2=[3,2]
    #   interseção = {3, 2} -> ordenada = [2, 3]
    # Exemplo 2 (à mão): l1=[1,4,3,34,653,2,5], l2=[5,7,1,5,9,653,121]
    #   interseção = {1, 5, 653} -> ordenada = [1, 5, 653]
    # Exemplo 3 (à mão): l1=[1,2], l2=[3,4] -> interseção vazia -> []
    return sorted(set(l1) & set(l2))


# Verificação dos exemplos resolvidos à mão
assert common([5, 3, 2, 8], [3, 2]) == [2, 3]
assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]
assert common([1, 2], [3, 4]) == []
