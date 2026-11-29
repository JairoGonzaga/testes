def is_equal_to_sum_even(n):
    # Exemplos resolvidos à mão:
    # n = 4: menor soma possível de 4 pares positivos é 2+2+2+2 = 8 > 4 -> False
    # n = 8: 2+2+2+2 = 8 -> True
    # n = 10: 2+2+2+4 = 10 -> True (é par e >= 8)
    # n = 9: ímpar, soma de pares é sempre par -> False
    #
    # Como a soma de 4 pares positivos é sempre par e o menor valor é 8,
    # basta verificar: n é par e n >= 8.
    return n % 2 == 0 and n >= 8
