def unique_digits(x):
    # Estratégia alternativa: filtrar por caracteres (string) em vez de aritmética modular.
    # Um número não tem dígito par se nenhum de seus caracteres estiver em "02468".
    even_chars = set("02468")
    result = [n for n in x if not (set(str(n)) & even_chars)]
    return sorted(result)
