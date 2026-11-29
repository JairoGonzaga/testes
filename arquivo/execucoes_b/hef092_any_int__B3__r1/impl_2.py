def any_int(x, y, z):
    def is_int(n):
        # Aceita apenas int (exclui bool, float, etc.)
        return isinstance(n, int) and not isinstance(n, bool)

    def sums_to(a, b, c):
        # Verifica se c == a + b, usando subtração para ser uma decomposição distinta
        return c - a == b

    if not (is_int(x) and is_int(y) and is_int(z)):
        return False

    return sums_to(y, z, x) or sums_to(x, z, y) or sums_to(x, y, z)
