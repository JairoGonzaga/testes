# Exemplos resolvidos à mão:
# any_int(5, 2, 7): 5 == 2 + 7? Não. 2 == 5 + 7? Não. 7 == 5 + 2? Sim. Todos inteiros -> True
# any_int(3, 2, 2): 3 == 2 + 2? Não. 2 == 3 + 2? Não. 2 == 3 + 2? Não. -> False
# any_int(3.6, -2.2, 2): 3.6 não é inteiro -> False (regra "todos inteiros")


def any_int(x, y, z):
    def is_int(n):
        # Aceita apenas int (exclui bool); floats como 3.0 não são considerados inteiros
        return isinstance(n, int) and not isinstance(n, bool)

    if not (is_int(x) and is_int(y) and is_int(z)):
        return False

    return x == y + z or y == x + z or z == x + y
