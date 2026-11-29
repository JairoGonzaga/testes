def solve(s):
    # Estratégia diferente: primeiro verifica se há letras; se não houver,
    # retorna a string invertida. Caso contrário, inverte o caso de cada letra
    # via mapeamento de caracteres construído com str.maketrans.
    has_letter = any(c.isalpha() for c in s)
    if not has_letter:
        return s[::-1]

    lower = "abcdefghijklmnopqrstuvwxyz"
    upper = lower.upper()
    table = str.maketrans(lower + upper, upper + lower)
    return s.translate(table)
