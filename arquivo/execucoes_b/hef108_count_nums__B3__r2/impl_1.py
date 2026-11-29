def count_nums(arr):
    """
    Retorna a quantidade de elementos de `arr` cuja soma dos dígitos
    (com sinal) é maior que zero.
    Para números negativos, o primeiro dígito carrega o sinal negativo.
    """
    count = 0
    for num in arr:
        digits = [int(d) for d in str(abs(num))]
        if num < 0:
            digits[0] = -digits[0]
        if sum(digits) > 0:
            count += 1
    return count
