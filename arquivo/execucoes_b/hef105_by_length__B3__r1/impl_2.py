def by_length(arr):
    # Estratégia alternativa: usa um mapeamento de contagem (histograma) em vez de sort + reverse.
    # Como a ordenação descendente de 1..9 equivale a iterar os dígitos de 9 até 1,
    # contamos as ocorrências válidas e emitimos os nomes na ordem desejada.
    names = {
        1: "One",
        2: "Two",
        3: "Three",
        4: "Four",
        5: "Five",
        6: "Six",
        7: "Seven",
        8: "Eight",
        9: "Nine",
    }

    counts = {d: 0 for d in range(1, 10)}
    for value in arr:
        # Ignora valores fora do intervalo [1, 9], inclusive não-inteiros estranhos
        if isinstance(value, int) and not isinstance(value, bool) and 1 <= value <= 9:
            counts[value] += 1

    result = []
    for digit in range(9, 0, -1):  # ordem decrescente: 9 ... 1
        result.extend([names[digit]] * counts[digit])
    return result
