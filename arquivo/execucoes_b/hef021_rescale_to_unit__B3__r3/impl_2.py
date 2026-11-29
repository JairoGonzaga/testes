from typing import List


def rescale_to_unit(numbers: List[float]) -> List[float]:
    """Aplica transformação linear: menor valor -> 0.0, maior valor -> 1.0.

    Estratégia alternativa: em vez de min/max diretos, ordena uma cópia
    e usa os extremos da lista ordenada; a escala é calculada como
    (x - lo) / (hi - lo).
    """
    ordered = sorted(numbers)
    lo = ordered[0]
    hi = ordered[-1]
    span = hi - lo
    return [(x - lo) / span for x in numbers]
