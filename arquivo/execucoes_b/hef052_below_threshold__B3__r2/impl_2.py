def below_threshold(l: list, t: int):
    # Estratégia diferente: redução por fold (acumulador booleano),
    # em vez de any()/all() ou loop com return antecipado.
    from functools import reduce

    def _step(acc: bool, x) -> bool:
        return acc and (x < t)

    return reduce(_step, l, True)
