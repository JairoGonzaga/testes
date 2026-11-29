def odd_count(lst):
    # Estratégia alternativa: template com substituição de marcadores via
    # str.replace, em vez de formatação direta com f-string/format.
    template = "the number of odd elements Xn the str X ng X of the Xnput."

    def count_odd_digits(s):
        # Conta dígitos ímpares contando caracteres cujo valor numérico é ímpar
        return sum(1 for ch in s if (ord(ch) - ord('0')) % 2 == 1)

    result = []
    for s in lst:
        n = str(count_odd_digits(s))
        result.append(template.replace("X", n))
    return result
