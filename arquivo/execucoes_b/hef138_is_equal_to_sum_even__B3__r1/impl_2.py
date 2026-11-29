def is_equal_to_sum_even(n):
    # Estratégia alternativa: decompor n = 2a + 2b + 2c + 2d com a, b, c, d >= 1.
    # Equivale a: n é par, e n/2 = a+b+c+d com cada parcela >= 1.
    # Isso é possível se e somente se n/2 >= 4, ou seja, n >= 8 e n par.
    if not isinstance(n, int) or isinstance(n, bool):
        return False
    if n % 2 != 0:
        return False
    half = n // 2
    return half >= 4
