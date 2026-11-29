from typing import List, Optional


def longest(strings: List[str]) -> Optional[str]:
    # Estratégia alternativa: reduzir a lista com functools.reduce,
    # mantendo o candidato atual e trocando somente quando estritamente maior,
    # o que preserva o primeiro em caso de empate.
    from functools import reduce

    if not strings:
        return None

    def _pick(best: str, current: str) -> str:
        return current if len(current) > len(best) else best

    return reduce(_pick, strings)
