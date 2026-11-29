from typing import List


def parse_nested_parens(paren_string: str) -> List[int]:
    """ Input to this function is a string represented multiple groups for nested parentheses separated by spaces.
    For each of the group, output the deepest level of nesting of parentheses.
    E.g. (()()) has maximum two levels of nesting while ((())) has three.

    >>> parse_nested_parens('(()()) ((())) () ((())()())')
    [2, 3, 1, 3]
    """

    def max_depth_via_prefix_sums(group: str) -> int:
        # Estratégia alternativa: em vez de contar profundidade com um
        # contador corrente, calcula-se o saldo acumulado (prefixo) de
        # abertas menos fechadas e toma-se o máximo desses saldos.
        # Para um grupo bem formado, o máximo do prefixo é a profundidade.
        balances = []
        balance = 0
        for ch in group:
            if ch == '(':
                balance += 1
            elif ch == ')':
                balance -= 1
            balances.append(balance)
        return max(balances, default=0)

    # Tokens separados por espaços; tokens vazios (múltiplos espaços) são ignorados.
    groups = paren_string.split()
    return [max_depth_via_prefix_sums(group) for group in groups]
