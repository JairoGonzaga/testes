def smallest_change(arr):
    """
    Retorna o número mínimo de elementos que precisam ser alterados para que
    o array fique palindrômico. Cada alteração pode trocar um elemento por
    qualquer outro valor.
    """
    n = len(arr)
    changes = 0
    for i in range(n // 2):
        if arr[i] != arr[n - 1 - i]:
            changes += 1
    return changes
