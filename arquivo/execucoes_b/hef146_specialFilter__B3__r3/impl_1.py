def specialFilter(nums):
    """Retorna quantos números em `nums` são maiores que 10 e têm
    primeiro e último dígito ímpares (1, 3, 5, 7, 9).
    Números negativos são avaliados pelo valor absoluto dos dígitos.
    """
    odd_digits = {'1', '3', '5', '7', '9'}
    count = 0
    for n in nums:
        if n > 10:
            digits = str(abs(n))
            if digits[0] in odd_digits and digits[-1] in odd_digits:
                count += 1
    return count
