def any_int(x, y, z):
    def is_int(n):
        return isinstance(n, int) and not isinstance(n, bool)

    if not (is_int(x) and is_int(y) and is_int(z)):
        return False

    return x == y + z or y == x + z or z == x + y
