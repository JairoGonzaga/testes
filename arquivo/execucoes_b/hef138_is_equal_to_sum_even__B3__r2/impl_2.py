def is_equal_to_sum_even(n):
    # Abordagem alternativa: a soma de 4 pares positivos mínimos é 2+2+2+2 = 8,
    # e qualquer soma de 4 pares positivos é par. Assim, n é representável
    # se e somente se n é par e n >= 8. Verificamos isso decompondo n em
    # metades: n = 2*m com m >= 4 significa que m pode ser escrito como
    # soma de 4 inteiros positivos (1 + 1 + 1 + (m - 3), com m - 3 >= 1).
    if n % 2 != 0:
        return False
    m = n // 2
    return m >= 4
