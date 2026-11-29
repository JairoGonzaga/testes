def is_nested(string):
    # Exemplos resolvidos à mão:
    # '[[]]'      -> pilha: [ [ ] ]  -> o ']' fecha um '[' que já estava aberto
    #                 abaixo dele (profundidade 2 atingida) -> True
    # '[][]'      -> profundidade máxima é 1, nunca há '[' aberto dentro de outro -> False
    # '[[][]]'    -> profundidade 2 atingida e fechada corretamente -> True
    # '[]]]]]]][[[[[]' -> o primeiro ']' após '[]' não tem par; a profundidade
    #                 máxima "válida" nunca chega a 2 -> False

    # Abordagem: percorrer a string mantendo a profundidade atual de colchetes
    # abertos que ainda casam com um fechamento válido. Uma subsequência aninhada
    # existe exatamente quando um '[' é aberto com profundidade já >= 1 e,
    # ao mesmo tempo, há um fechamento posterior que o valida. Para isso, usamos
    # uma pilha com registro de índices e verificamos se algum par válido
    # está contido em outro par válido.

    stack = []
    pairs = []  # lista de pares (abertura, fechamento) válidos
    for i, ch in enumerate(string):
        if ch == '[':
            stack.append(i)
        elif ch == ']':
            if stack:
                pairs.append((stack.pop(), i))
            # ']' sem abertura correspondente é simplesmente ignorado

    # Existe aninhamento se algum par está estritamente dentro de outro par.
    for (a1, b1) in pairs:
        for (a2, b2) in pairs:
            if (a1, b1) != (a2, b2) and a1 < a2 and b2 < b1:
                return True
    return False
