def move_one_ball(arr):
    # Estratégia alternativa: contar "quedas" (pares consecutivos fora de ordem)
    # de forma circular. Uma rotação de um array de elementos únicos está
    # ordenada se e somente se, percorrendo circularmente, ocorre no máximo
    # uma descida (arr[i] > arr[i+1]) considerando o wrap-around arr[-1] -> arr[0].
    n = len(arr)
    if n <= 1:
        return True

    descents = 0
    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            descents += 1

    return descents <= 1
