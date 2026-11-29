def is_nested(string):
    '''
    Create a function that takes a string as input which contains only square brackets.
    The function should return True if and only if there is a valid subsequence of brackets
    where at least one bracket in the subsequence is nested.
    '''
    # Procura uma subsequência válida de colchetes com ao menos um nível de aninhamento.
    # Um par '[' ... ']' está aninhado se existe um par válido dentro dele,
    # ou seja, se há um '[' seguido (em algum ponto) de outro '[' que fecha antes do externo.
    # Equivalente: existe um índice onde a profundidade de abertura chega a 2 numa subsequência válida.
    # Para cada '[' no índice i, procuramos um '[' posterior j e um ']' posterior k tal que
    # j < k, formando um par válido dentro de um par externo que fecha após k.
    opening = []
    # Mantém a profundidade de pares válidos: ao fechar um par, verificamos se o par
    # interior de algum par externo já ocorreu.
    depth = 0
    nested_found = False
    for ch in string:
        if ch == '[':
            depth += 1
            opening.append(depth)
        elif ch == ']':
            if depth > 0:
                # Fecha um par. Se havia pelo menos um par aberto dentro dele
                # (indicado por já ter sido registrado um fechamento aninhado), há aninhamento.
                depth -= 1
                if depth + 1 >= 2:
                    nested_found = True
    return nested_found
