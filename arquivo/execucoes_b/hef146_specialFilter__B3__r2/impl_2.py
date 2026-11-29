def specialFilter(nums):
    # Estratégia alternativa: trabalhar com a string dos dígitos de cada número
    # em vez de aritmética com divisão/módulo.
    odd_digits = set("13579")

    count = 0
    for n in nums:
        if n <= 10:
            continue
        digits = str(abs(n))  # o sinal não afeta os dígitos
        if digits[0] in odd_digits and digits[-1] in odd_digits:
            count += 1
    return count
