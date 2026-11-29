def digitSum(s):
    # Estratégia alternativa: soma via redução funcional sobre os códigos ASCII
    # dos caracteres maiúsculos, usando uma tabela de pertinência por intervalo.
    def _is_upper_ascii(ch):
        return "A" <= ch <= "Z"

    return sum(
        ord(ch) for ch in s if _is_upper_ascii(ch)
    ) if s else 0
