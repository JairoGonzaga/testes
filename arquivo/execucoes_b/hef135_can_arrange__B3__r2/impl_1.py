def can_arrange(arr):
    """Retorna o maior índice i tal que arr[i] < arr[i-1].

    Se nenhum elemento se enquadrar nessa condição, retorna -1.
    """
    result = -1
    for i in range(1, len(arr)):
        if arr[i] < arr[i - 1]:
            result = i
    return result
