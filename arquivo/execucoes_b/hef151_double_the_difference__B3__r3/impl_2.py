def double_the_difference(lst):
    # Estratégia alternativa: pipeline funcional com filter/map/sum, usando
    # uma função auxiliar que decide se um elemento é um inteiro ímpar não negativo.

    def _is_odd_non_negative_int(x):
        # Exclui booleanos (bool é subclasse de int em Python)
        if isinstance(x, bool) or not isinstance(x, int):
            return False
        return x >= 0 and x % 2 == 1

    return sum(map(lambda x: x * x, filter(_is_odd_non_negative_int, lst)))
