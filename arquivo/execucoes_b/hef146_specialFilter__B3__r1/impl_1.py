def specialFilter(nums):
    """Retorna a quantidade de elementos de `nums` que são maiores que 10
    e cujo primeiro e último dígitos são ambos ímpares (1, 3, 5, 7, 9).
    Números negativos são considerados pelo valor absoluto de seus dígitos.
    """
    odd_digits = {'1', '3', '5', '7', '9'}
    count = 0
    for num in nums:
        if num > 10:
            digits = str(abs(num))
            if digits[0] in odd_digits and digits[-1] in odd_digits:
                count += 1
    return count
