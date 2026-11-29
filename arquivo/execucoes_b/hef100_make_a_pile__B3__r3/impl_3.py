def make_a_pile(n):
    # Exemplos resolvidos à mão:
    # n = 3 (ímpar): 1º nível = 3; próximo ímpar após 3 = 5; depois 7 -> [3, 5, 7]
    # n = 4 (par):   1º nível = 4; próximo par após 4 = 6; depois 8 -> [4, 6, 8]
    # n = 1 (ímpar): 1º nível = 1 -> [1]
    # Cada nível seguinte soma 2 ao anterior (a paridade é preservada),
    # então o i-ésimo nível (i começando em 0) é n + 2*i.
    return [n + 2 * i for i in range(n)]
