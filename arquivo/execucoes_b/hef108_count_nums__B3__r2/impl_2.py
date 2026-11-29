def count_nums(arr):
    # Estratégia alternativa: converter cada número em uma sequência de
    # dígitos com sinal, usando a string representation e somando via reduce-like
    # acumulação, ao invés de divisões sucessivas por 10.

    def signed_digit_sum(n):
        s = str(n)
        if s.startswith('-'):
            # Primeiro dígito assume o sinal negativo; os demais são positivos.
            digits = [int(c) for c in s[1:]]
            if not digits:
                return 0
            digits[0] = -digits[0]
        else:
            digits = [int(c) for c in s]
        total = 0
        for d in digits:
            total += d
        return total

    count = 0
    for value in arr:
        if signed_digit_sum(value) > 0:
            count += 1
    return count
