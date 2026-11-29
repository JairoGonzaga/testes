def double_the_difference(lst):
    # Estratégia alternativa: redução funcional com filtro por predicado
    # composto, em vez de um laço explícito com condicional.
    def is_counted(x):
        # Apenas inteiros (exclui bool, que é subclasse de int) e ímpares
        # não negativos contribuem.
        return (
            isinstance(x, int)
            and not isinstance(x, bool)
            and x >= 0
            and x % 2 == 1
        )

    from functools import reduce
    return reduce(lambda acc, x: acc + x * x, filter(is_counted, lst), 0)
