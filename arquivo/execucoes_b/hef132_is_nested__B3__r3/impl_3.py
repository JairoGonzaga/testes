def is_nested(string):
    # Exemplos resolvidos à mão:
    # '[[]]'        -> pilha: [ [ ] ]  -> o ']' fecha um '[' que já estava aberto
    #                  sobre outro '[' => existe colchete aninhado => True
    # '[][]'        -> dois pares consecutivos, nenhum dentro de outro => False
    # '[[]][['      -> '[[]]' é um subsequência válida com aninhamento => True
    #
    # Estratégia: percorrer a string mantendo a profundidade atual.
    # Um aninhamento válido existe se, ao fechar um colchete, a profundidade
    # antes de fechar era >= 2 (ou seja, há um '[' externo ainda aberto).
    # Usamos uma pilha de profundidade e uma flag de "subsequência nested".

    depth = 0          # profundidade atual de colchetes abertos
    nested = False     # se encontramos um par fechado dentro de outro aberto
    max_open_before_close = 0

    for ch in string:
        if ch == '[':
            depth += 1
        elif ch == ']':
            if depth > 0:
                # este ']' fecha um '[' existente
                if depth >= 2:
                    # há pelo menos um '[' externo ainda aberto:
                    # o par atual está aninhado dentro de outro
                    nested = True
                depth -= 1
            # se depth == 0, o ']' é ignorado (não forma subsequência válida)

    return nested
