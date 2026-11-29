def solution(lst):
    """Given a non-empty list of integers, return the sum of all of the odd elements that are in even positions."""
    def _is_even_position(idx):
        # índice par <=> bit menos significativo é 0
        return (idx & 1) == 0

    def _is_odd_value(value):
        # valor ímpar <=> bit menos significativo é 1 (funciona para negativos também)
        return (value & 1) == 1

    return sum(
        value
        for idx, value in enumerate(lst)
        if _is_even_position(idx) and _is_odd_value(value)
    )
