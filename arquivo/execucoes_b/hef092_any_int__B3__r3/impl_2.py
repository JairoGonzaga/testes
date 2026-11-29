def any_int(x, y, z):
    def is_int(n):
        # Aceita apenas tipos inteiros (exclui bool, float, str, etc.)
        return type(n) is int

    def sum_matches(a, b, c):
        # Verifica se c é a soma de a e b, por subtração
        return c - (a + b) == 0

    if not (is_int(x) and is_int(y) and is_int(z)):
        return False

    return sum_matches(x, y, z) or sum_matches(y, x, z) or sum_matches(z, x, y)
