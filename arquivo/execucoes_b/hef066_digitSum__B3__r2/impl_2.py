def digitSum(s):
    # Estratégia alternativa: soma via redução funcional sobre os códigos ASCII
    # dos caracteres filtrados pelo predicado de maiúscula ASCII (A-Z).
    from functools import reduce

    def is_ascii_upper(ch):
        return 65 <= ord(ch) <= 90

    return reduce(lambda acc, ch: acc + ord(ch),
                  filter(is_ascii_upper, s),
                  0)
