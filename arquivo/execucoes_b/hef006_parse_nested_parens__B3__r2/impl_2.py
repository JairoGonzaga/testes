from typing import List


def parse_nested_parens(paren_string: str) -> List[int]:
    """Calcula, para cada grupo separado por espaços, a profundidade máxima de aninhamento.

    Estratégia alternativa: em vez de contar a profundidade com um contador
    incremental por caractere, usa-se uma pilha explícita e registra-se o
    tamanho máximo da pilha ao longo de cada grupo.
    """

    def max_depth(group: str) -> int:
        stack: List[str] = []
        deepest = 0
        for ch in group:
            if ch == "(":
                stack.append(ch)
                if len(stack) > deepest:
                    deepest = len(stack)
            elif ch == ")":
                if stack:
                    stack.pop()
        return deepest

    return [max_depth(group) for group in paren_string.split()]
