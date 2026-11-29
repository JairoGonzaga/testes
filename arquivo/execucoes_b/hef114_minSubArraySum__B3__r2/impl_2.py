def minSubArraySum(nums):
    # Estratégia alternativa: prefix sums + varredura do mínimo.
    # soma_min(sub-array que termina em i) = prefixo[i+1] - max(prefixo[j]) para j <= i,
    # onde j ranges sobre índices de prefixo válidos (0..i).
    # Equivalentemente, mantemos o maior prefixo visto até o momento.
    if not nums:
        return 0
    prefix = 0
    max_prefix_seen = 0  # prefixo vazio (índice 0) é candidato
    best = None
    for x in nums:
        prefix += x
        candidato = prefix - max_prefix_seen
        if best is None or candidato < best:
            best = candidato
        if prefix > max_prefix_seen:
            max_prefix_seen = prefix
    return best
