def any_int(x, y, z):
    def is_int(v):
        # Aceita apenas inteiros (exclui float, inclusive 3.0, e bool)
        return isinstance(v, int) and not isinstance(v, bool)

    if not (is_int(x) and is_int(y) and is_int(z)):
        return False

    # Verifica se algum dos três é igual à soma dos outros dois
    # equivale a checar se x + y - z == 0, x + z - y == 0 ou y + z - x == 0
    return (x + y == z) or (x + z == y) or (y + z == x)
