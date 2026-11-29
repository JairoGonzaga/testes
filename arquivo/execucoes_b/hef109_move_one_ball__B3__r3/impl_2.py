def move_one_ball(arr):
    # Estratégia alternativa: contar "quebras" na sequência circular.
    # Um array é uma rotação de sua versão ordenada exatamente quando,
    # percorrendo os pares circulares (arr[i], arr[(i+1) % n]), existe no máximo
    # uma posição em que o valor decresce (arr[i] > arr[i+1]) — considerando
    # também o par de fechamento (último, primeiro).
    n = len(arr)
    if n <= 1:
        return True

    descents = 0
    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            descents += 1
            if descents > 1:
                return False
    return descents == 1 or descents == 0
