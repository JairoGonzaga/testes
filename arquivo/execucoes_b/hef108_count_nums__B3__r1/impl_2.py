def count_nums(arr):
    # Estratégia alternativa: converter cada número em string e avaliar
    # os dígitos com sinal, em vez de usar aritmética com divmod.
    def signed_digit_sum(n):
        s = str(n)
        if s.startswith('-'):
            # O primeiro dígito assume sinal negativo; os demais são positivos
            digits = [int(c) for c in s[1:]]
            if not digits:
                return 0
            digits[0] = -digits[0]
            return sum(digits)
        return sum(int(c) for c in s)

    return sum(1 for x in arr if signed_digit_sum(x) > 0)
