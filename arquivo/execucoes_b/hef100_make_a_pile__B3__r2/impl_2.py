def make_a_pile(n):
    # Estratégia alternativa: a sequência é uma progressão aritmética com passo 2,
    # começando em n. Como o próximo ímpar/par de n é sempre n + 2, basta
    # gerar n termos de n até n + 2*(n-1) usando range com passo 2.
    # Ex.: n=3 -> range(3, 3 + 2*3, 2) -> 3, 5, 7
    return list(range(n, n + 2 * n, 2))
