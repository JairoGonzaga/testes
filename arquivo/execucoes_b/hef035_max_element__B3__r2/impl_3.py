def max_element(l: list):
    # Exemplos resolvidos à mão:
    # max_element([1, 2, 3]) -> começa com 1; 2 > 1 -> 2; 3 > 2 -> 3  => 3
    # max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) -> varredura mantém o maior: 5,5,5,5,5,5,9,9,123,123,123 => 123
    # max_element([-7, -2, -9]) -> começa com -7; -2 > -7 -> -2; -9 não supera -2 => -2
    if not l:
        raise ValueError("max_element() arg is an empty sequence")
    maior = l[0]
    for x in l[1:]:
        if x > maior:
            maior = x
    return maior
