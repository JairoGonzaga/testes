def minSubArraySum(nums):
    # Exemplos resolvidos à mão:
    # [2, 3, 4, 1, 2, 4]: subarrays não vazios com menor soma -> [1] = 1
    # [-1, -2, -3]: menor soma é o subarray inteiro = -6
    # [5]: único subarray não vazio = [5] = 5
    #
    # Algoritmo (Kadane invertido): acompanha a menor soma de um subarray
    # terminando na posição atual, e o mínimo global.
    best = nums[0]
    current = nums[0]
    for x in nums[1:]:
        current = min(x, current + x)
        best = min(best, current)
    return best
