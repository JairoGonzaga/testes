def is_nested(string):
    # Estratégia alternativa: encontrar pares de colchetes com uma pilha de índices
    # e verificar se algum par interno está contido em outro par (aninhamento).
    # Um par (i, j) é "nested" se existe outro par (k, l) com k < i e j < l.
    # Só consideramos subsequências válidas: pares formados por correspondência
    # de colchetes, como em uma pilha comum.

    pairs = []
    stack = []
    for idx, ch in enumerate(string):
        if ch == '[':
            stack.append(idx)
        elif ch == ']':
            if stack:
                open_idx = stack.pop()
                pairs.append((open_idx, idx))
            # ']' sem par correspondente é simplesmente ignorado

    # Verifica se existe algum par totalmente contido em outro
    for (i, j) in pairs:
        for (k, l) in pairs:
            if k < i and j < l:
                return True
    return False
