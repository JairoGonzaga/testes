def make_a_pile(n):
    # Estratégia alternativa: a sequência é uma progressão aritmética com passo 2,
    # começando em n. Basta gerar n termos com range(n, n + 2*n, 2), que resulta
    # em n, n+2, n+4, ... Para n ímpar, todos os termos são ímpares; para n par,
    # todos são pares, coincidindo com a regra "próximo ímpar/par".
    return list(range(n, n + 2 * n, 2))
