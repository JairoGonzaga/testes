def move_one_ball(arr):
    # Estratégia alternativa: contar "quebras" na sequência circular.
    # Um array é uma rotação de um array ordenado se e somente se, ao
    # percorrer os pares circulares (arr[i], arr[(i+1) % n]), houver no
    # máximo uma posição em que o próximo elemento é menor que o atual.
    n = len(arr)
    if n <= 1:
        return True

    descidas = 0
    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            descidas += 1
            if descidas > 1:
                return False
    return True
