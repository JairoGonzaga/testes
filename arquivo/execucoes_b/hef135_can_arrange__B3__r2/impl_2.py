def can_arrange(arr):
    """Retorna o maior índice i tal que arr[i] < arr[i-1], ou -1 se não existir.

    Estratégia: um array sem duplicatas só é crescente se for igual à sua
    versão ordenada. Percorremos as posições de trás para frente e a primeira
    posição em que o elemento difere do valor ordenado correspondente marca
    uma quebra de ordem; o índice retornado é o da maior quebra, ou seja, o
    maior i com arr[i] < arr[i-1].
    """
    ordered = sorted(arr)
    # Procura de trás para frente a maior posição fora de ordem.
    for i in range(len(arr) - 1, 0, -1):
        if arr[i] != ordered[i]:
            # A posição i está fora do lugar; a quebra ocorre em i
            # se o elemento for menor que o anterior.
            if arr[i] < arr[i - 1]:
                return i
    return -1
