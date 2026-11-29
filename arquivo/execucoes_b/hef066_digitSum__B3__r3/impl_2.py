def digitSum(s):
    # Estratégia diferente: soma os códigos ASCII via redução funcional,
    # filtrando caracteres maiúsculos pela faixa de códigos 'A'..'Z' (65..90).
    from functools import reduce

    def is_upper_ascii(code):
        return 65 <= code <= 90

    codes = map(ord, s)
    upper_codes = filter(is_upper_ascii, codes)
    return reduce(lambda acc, c: acc + c, upper_codes, 0)
