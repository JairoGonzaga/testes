def odd_count(lst):
    # Estratégia alternativa: usar um template com placeholder e substituir
    # o token "i" pelo contador de dígitos ímpares de cada string.
    template = "the number of odd elements in the string i of the input."

    def _count_odd_digits(s):
        # Conta dígitos ímpares via tabela de consulta sobre caracteres.
        odd_digits = frozenset("13579")
        return sum(1 for ch in s if ch in odd_digits)

    result = []
    for s in lst:
        n = _count_odd_digits(s)
        # Substitui cada 'i' do template pelo número, na ordem original.
        result.append(template.replace("i", str(n)))
    return result
