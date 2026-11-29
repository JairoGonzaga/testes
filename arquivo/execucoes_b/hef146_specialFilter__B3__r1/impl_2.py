def specialFilter(nums):
    # Estratégia alternativa: trabalhar com strings dos dígitos em vez de aritmética.
    # Um número é válido se seu valor absoluto tem mais de um dígito ... na verdade,
    # a regra exige valor > 10 (com sinal), então filtramos primeiro por valor.
    odd_digits = set("13579")
    count = 0
    for n in nums:
        if n > 10:
            digits = str(abs(n))
            if digits[0] in odd_digits and digits[-1] in odd_digits:
                count += 1
    return count
