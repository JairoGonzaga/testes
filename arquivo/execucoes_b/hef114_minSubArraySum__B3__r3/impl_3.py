def minSubArraySum(nums):
    # Exemplos resolvidos à mão:
    # [2, 3, 4, 1, 2, 4]: subarrays não vazios, menor soma é o elemento 1 -> 1
    # [-1, -2, -3]: menor soma é o subarray inteiro -1 + -2 + -3 = -6
    # [5, -1, -2]: subarray [-1, -2] tem soma -3, que é menor que -1 e que 5, e
    #   que -3 + 5 - 1... -> resultado -3 (subarray [-1, -2])
    #
    # Algoritmo: programação dinâmica estilo Kadane invertido.
    # Mantém a menor soma de um subarray terminando na posição atual.
    best = nums[0]
    current = nums[0]
    for x in nums[1:]:
        current = min(x, current + x)
        best = min(best, current)
    return best
