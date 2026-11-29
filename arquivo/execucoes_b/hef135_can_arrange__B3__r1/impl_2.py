def can_arrange(arr):
    # Estratégia: comparar o array com sua versão ordenada.
    # Um elemento viola a regra exatamente quando ele não é maior que o
    # anterior; numa sequência sem duplicatas, isso ocorre sse a posição i
    # de arr difere da posição i do array ordenado em alguma das quebras.
    # Usamos a ordenação para identificar, em cada posição, se o elemento
    # ocupa o lugar correto em relação à sequência ordenada de pares
    # adjacentes.
    n = len(arr)
    if n < 2:
        return -1

    # Pares adjacentes (anterior, atual) gerados por zip, indexados por i
    # (índice do elemento atual). Um índice i>=1 é violador se arr[i] < arr[i-1].
    indices_violadores = [
        i for i, (anterior, atual) in enumerate(zip(arr, arr[1:]), start=1)
        if not (atual > anterior)
    ]
    return max(indices_violadores) if indices_violadores else -1
