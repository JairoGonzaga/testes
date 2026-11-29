from typing import List


def separate_paren_groups(paren_string: str) -> List[str]:
    # Estratégia alternativa: em vez de um contador de profundidade com
    # acumulador explícito, usamos uma pilha de posições de abertura e
    # fatiamos a string original (sem espaços) assim que um grupo fecha.
    stripped = "".join(ch for ch in paren_string if ch != " ")
    groups: List[str] = []
    open_positions: List[int] = []
    group_start = None

    for index, char in enumerate(stripped):
        if char == "(":
            if not open_positions:
                group_start = index
            open_positions.append(index)
        elif char == ")":
            open_positions.pop()
            if not open_positions:
                groups.append(stripped[group_start:index + 1])
                group_start = None

    return groups
