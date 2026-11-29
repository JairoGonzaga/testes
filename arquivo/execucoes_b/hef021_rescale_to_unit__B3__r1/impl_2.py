from typing import List


def rescale_to_unit(numbers: List[float]) -> List[float]:
    # Estratégia alternativa: ordena uma cópia para obter min e max,
    # e aplica a transformação linear (x - min) / (max - min) via mapeamento.
    lo, hi = min(numbers), max(numbers)
    span = hi - lo
    return list(map(lambda x: (x - lo) / span, numbers))
