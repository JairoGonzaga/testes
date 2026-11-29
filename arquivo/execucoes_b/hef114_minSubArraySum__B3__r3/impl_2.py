def minSubArraySum(nums):
    # Estratégia alternativa: transformar o problema em "menor soma de subarray"
    # via prefixos. Para cada índice j, o menor subarray terminando em j é
    # prefix[j+1] - max(prefix[0..j]), ou seja, a diferença entre o prefixo atual
    # e o maior prefixo anterior. Mantemos o máximo prefixo visto até então.
    # Como o subarray precisa ser não vazio, começamos com prefix[0] = 0 e
    # consideramos apenas subarrays com início em i <= j.
    best = None
    prefix = 0
    max_prefix = 0  # maior prefixo entre os índices 0..j (inclui prefixo vazio)
    for x in nums:
        prefix += x
        candidate = prefix - max_prefix
        if best is None or candidate < best:
            best = candidate
        if prefix > max_prefix:
            max_prefix = prefix
    return best
