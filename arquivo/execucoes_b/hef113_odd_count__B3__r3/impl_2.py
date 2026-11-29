def odd_count(lst):
    # Estratégia alternativa: construir o template uma única vez e
    # substituir o marcador "i" por contagem de dígitos ímpares via str.translate.
    template = "the number of odd elements in the string i of the input."

    def _count_odd_digits(s):
        # Conta dígitos ímpares usando conjunto de caracteres ímpares
        odd_chars = frozenset("13579")
        return sum(1 for ch in s if ch in odd_chars)

    def _render(count):
        # Substitui cada 'i' do template pelo dígito/número de forma posicional
        digits = str(count)
        return template.replace("i", digits)

    result = []
    for s in lst:
        result.append(_render(_count_odd_digits(s)))
    return result
