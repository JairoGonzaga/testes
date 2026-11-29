def unique_digits(x):
    # Estratégia alternativa: filtrar via conjunto de dígitos pares proibidos,
    # usando verificação com str.translate/set em vez de iteração dígito a dígito.
    _EVEN_DIGITS = frozenset("02468")

    def _has_no_even_digit(n):
        return not (_EVEN_DIGITS & set(str(n)))

    return sorted(n for n in x if _has_no_even_digit(n))
