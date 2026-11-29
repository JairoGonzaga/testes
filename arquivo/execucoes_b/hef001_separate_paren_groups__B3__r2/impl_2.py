from typing import List


def separate_paren_groups(paren_string: str) -> List[str]:
    # Estratégia alternativa: em vez de rastrear profundidade com um contador
    # e fatiar a string, varremos caractere a caractere acumulando um buffer
    # e fechamos um grupo sempre que o saldo volta a zero.
    groups: List[str] = []
    buffer: List[str] = []
    balance = 0
    for ch in paren_string:
        if ch == " ":
            continue
        buffer.append(ch)
        balance += 1 if ch == "(" else -1
        if balance == 0:
            groups.append("".join(buffer))
            buffer = []
    return groups
