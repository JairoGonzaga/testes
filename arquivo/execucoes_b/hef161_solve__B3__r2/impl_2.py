def solve(s):
    # Estratégia alternativa: particiona os caracteres em letras/não-letras
    # via list comprehension sobre str.swapcase, e decide pelo conjunto de letras.
    has_letter = any(ch.isalpha() for ch in s)
    if not has_letter:
        return s[::-1]
    return "".join(ch.swapcase() if ch.isalpha() else ch for ch in s)
