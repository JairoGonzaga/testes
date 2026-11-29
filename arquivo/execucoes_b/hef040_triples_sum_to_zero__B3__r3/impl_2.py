def triples_sum_to_zero(l: list):
    """
    Retorna True se existirem três elementos distintos (por posição) na lista
    cuja soma seja zero, e False caso contrário.

    Estratégia alternativa: em vez de três laços aninhados, ordena uma cópia
    da lista e, para cada índice i como "primeiro" elemento, usa dois ponteiros
    (esquerda/direita) sobre o restante da lista ordenada para encontrar um par
    cuja soma seja -l[i].
    """
    n = len(l)
    if n < 3:
        return False

    ordenada = sorted(l)

    for i in range(n - 2):
        alvo = -ordenada[i]
        esquerda = i + 1
        direita = n - 1
        while esquerda < direita:
            soma_par = ordenada[esquerda] + ordenada[direita]
            if soma_par == alvo:
                return True
            if soma_par < alvo:
                esquerda += 1
            else:
                direita -= 1

    return False
