def minSubArraySum(nums):
    # Kadane invertido: min_ending_here é a menor soma de um sub-array
    # não vazio que termina na posição atual; min_so_far é o mínimo global.
    min_ending_here = nums[0]
    min_so_far = nums[0]
    for x in nums[1:]:
        min_ending_here = min(x, min_ending_here + x)
        if min_ending_here < min_so_far:
            min_so_far = min_ending_here
    return min_so_far
