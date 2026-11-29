def max_element(l: list):
    # Exemplos resolvidos à mão:
    # max_element([1, 2, 3]) -> percorre: 1, depois 2 > 1 -> 2, depois 3 > 2 -> 3. Resultado: 3
    # max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) -> maior valor é 123. Resultado: 123
    # max_element([-7, -2, -9]) -> maior valor é -2. Resultado: -2
    if not l:
        raise ValueError("max_element() arg is an empty sequence")
    maior = l[0]
    for x in l[1:]:
        if x > maior:
            maior = x
    return maior
