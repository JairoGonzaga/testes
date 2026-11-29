def double_the_difference(lst):
    # Estratégia alternativa: pipeline funcional com filter/map/sum,
    # usando um predicado auxiliar para "inteiro, não negativo e ímpar".

    def _is_positive_odd_int(x):
        # Exclui bool (subclasse de int) e aceita apenas inteiros reais
        if isinstance(x, bool) or not isinstance(x, int):
            return False
        return x >= 0 and x % 2 == 1

    return sum(map(lambda x: x * x, filter(_is_positive_odd_int, lst or [])))
