from typing import List


def separate_paren_groups(paren_string: str) -> List[str]:
    # Estratégia alternativa: acumula profundidade com um contador inteiro
    # e fecha um grupo sempre que a profundidade volta a zero.
    groups: List[str] = []
    current: List[str] = []
    depth = 0
    for ch in paren_string:
        if ch == ' ':
            continue
        if ch == '(':
            depth += 1
            current.append(ch)
        elif ch == ')':
            depth -= 1
            current.append(ch)
            if depth == 0:
                groups.append(''.join(current))
                current = []
    return groups
