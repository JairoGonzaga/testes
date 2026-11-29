def make_a_pile(n):
    # Estratégia alternativa: a sequência é uma progressão aritmética com passo 2,
    # começando em n. Assim, o k-ésimo nível (índice k, começando em 0) é n + 2k.
    # Isso equivale a "próximo ímpar" quando n é ímpar e "próximo par" quando n é par.
    return [n + 2 * k for k in range(n)]
