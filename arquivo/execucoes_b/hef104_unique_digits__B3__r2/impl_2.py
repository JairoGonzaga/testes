def unique_digits(x):
    """Return sorted list of elements in x that contain no even digit."""

    def has_no_even_digit(n):
        # Estratégia alternativa: checar dígitos via conjunto de dígitos pares
        # em vez de testar o resto da divisão por 2 de cada dígito.
        even_digits = set("02468")
        return not any(ch in even_digits for ch in str(abs(n)))

    filtered = [n for n in x if has_no_even_digit(n)]
    return sorted(filtered)
