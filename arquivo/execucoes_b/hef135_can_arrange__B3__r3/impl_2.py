def can_arrange(arr):
    # Estratégia alternativa: varrer de trás para frente, procurando o maior
    # índice i tal que arr[i] < arr[i-1]. O primeiro encontrado (de trás pra
    # frente) é exatamente o maior índice válido.
    for i in range(len(arr) - 1, 0, -1):
        if arr[i] < arr[i - 1]:
            return i
    return -1
