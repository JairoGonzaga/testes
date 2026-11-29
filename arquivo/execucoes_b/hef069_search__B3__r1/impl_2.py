def search(lst):
    # Abordagem alternativa: ordena os valores em ordem decrescente e
    # percorre os grupos de valores iguais, sem usar Counter nem dict.
    if not lst:
        return -1

    ordenada = sorted(lst, reverse=True)
    resultado = -1
    i = 0
    n = len(ordenada)
    while i < n:
        valor = ordenada[i]
        j = i
        while j < n and ordenada[j] == valor:
            j += 1
        frequencia = j - i
        if valor > 0 and frequencia >= valor:
            # Como a lista está em ordem decrescente, o primeiro valor
            # válido encontrado já é o maior.
            return valor
        i = j
    return resultado
