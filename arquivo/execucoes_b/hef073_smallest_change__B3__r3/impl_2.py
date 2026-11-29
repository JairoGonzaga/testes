def smallest_change(arr):
    # Estratégia alternativa: contar pares de posições simétricas (i, n-1-i)
    # cujos valores diferem, usando zip sobre a lista e sua versão invertida.
    # Cada par divergente exige exatamente uma alteração.
    n = len(arr)
    pares = zip(arr[: n // 2], reversed(arr[n - n // 2 :]))
    return sum(1 for esquerda, direita in pares if esquerda != direita)
