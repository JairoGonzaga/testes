def minSubArraySum(nums):
    # Estratégia alternativa: transformar o problema em "maior soma de subarray"
    # negando os elementos (Kadane invertido via prefixos).
    # Mínima soma de subarray não vazio = -(máxima soma de subarray não vazio de -nums).
    # Usamos prefixos: para cada fim j, a menor soma termina em j é
    # prefix[j+1] - max(prefix[0..j]) ... aqui calculamos via mínimo de prefixos.
    best = None
    prefix = 0
    max_prefix_before = 0  # menor prefixo visto até agora (inclui o vazio, prefix 0)
    for x in nums:
        prefix += x
        # subarray terminando na posição atual: prefix - (maior prefixo anterior)
        # para minimizar, queremos subtrair o MAIOR prefixo anterior.
        candidate = prefix - max_prefix_before
        if best is None or candidate < best:
            best = candidate
        if prefix > max_prefix_before:
            max_prefix_before = prefix
    return best
