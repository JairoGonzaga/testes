from typing import List, Optional


def longest(strings: List[str]) -> Optional[str]:
    # Estratégia alternativa: redução com functools.reduce.
    # Mantém o acumulador atual e substitui apenas quando o candidato for
    # estritamente mais longo, preservando o primeiro em caso de empate.
    from functools import reduce

    if not strings:
        return None

    def _pick(best: str, candidate: str) -> str:
        return candidate if len(candidate) > len(best) else best

    return reduce(_pick, strings)
