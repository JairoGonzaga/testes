def specialFilter(nums):
    # Estratégia alternativa: trabalhar com strings dos dígitos em vez de aritmética.
    # Um número é válido se for > 10 e seu primeiro e último dígito forem ímpares.
    # Valores negativos: o sinal '-' não é considerado; usamos o valor absoluto.
    odd_digits = set("13579")
    count = 0
    for n in nums:
        if n <= 10:
            continue
        digits = str(abs(n))
        if digits[0] in odd_digits and digits[-1] in odd_digits:
            count += 1
    return count
