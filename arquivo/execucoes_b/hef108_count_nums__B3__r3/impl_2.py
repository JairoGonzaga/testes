def count_nums(arr):
    def signed_digit_sum(n):
        # Dígitos com sinal: o primeiro dígito leva o sinal do número.
        # Ex.: -123 -> [-1, 2, 3]; 123 -> [1, 2, 3]
        digits = [int(c) for c in str(abs(n))]
        if n < 0:
            digits[0] = -digits[0]
        return sum(digits)

    return sum(1 for x in arr if signed_digit_sum(x) > 0)
