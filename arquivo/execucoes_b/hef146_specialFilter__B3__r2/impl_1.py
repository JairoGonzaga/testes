def specialFilter(nums):
    """Retorna quantos elementos de nums são maiores que 10 e têm
    primeiro e último dígito ímpares (1, 3, 5, 7, 9).
    """
    count = 0
    for n in nums:
        if n > 10:
            s = str(abs(n))
            if int(s[0]) % 2 == 1 and int(s[-1]) % 2 == 1:
                count += 1
    return count
