from typing import List, Optional


def longest(strings: List[str]) -> Optional[str]:
    # Estratégia alternativa: redução com functools.reduce.
    # Mantém um acumulador (melhor até agora) e só substitui quando
    # o candidato for estritamente mais longo, o que preserva o primeiro
    # em caso de empate.
    from functools import reduce

    if not strings:
        return None

    def _pick(best: str, candidate: str) -> str:
        return candidate if len(candidate) > len(best) else best

    return reduce(_pick, strings)
