from typing import List


def parse_nested_parens(paren_string: str) -> List[int]:
    """ Input to this function is a string represented multiple groups for nested parentheses separated by spaces.
    For each of the group, output the deepest level of nesting of parentheses.
    E.g. (()()) has maximum two levels of nesting while ((())) has three.

    >>> parse_nested_parens('(()()) ((())) () ((())()())')
    [2, 3, 1, 3]
    """

    def max_depth(group: str) -> int:
        # Estratégia alternativa: acumula a profundidade com soma de +1/-1
        # e registra o pico, em vez de manter um contador explícito de máximo.
        steps = [1 if ch == "(" else -1 for ch in group if ch in "()"]
        depth = 0
        peak = 0
        for step in steps:
            depth += step
            if depth > peak:
                peak = depth
        return peak

    # str.split() sem argumentos já descarta espaços em excesso e grupos vazios.
    return [max_depth(group) for group in paren_string.split()]
