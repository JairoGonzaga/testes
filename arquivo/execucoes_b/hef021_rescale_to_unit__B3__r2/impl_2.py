from typing import List


def rescale_to_unit(numbers: List[float]) -> List[float]:
    """Aplica transformação linear: menor valor -> 0.0, maior valor -> 1.0.

    Estratégia alternativa: em vez de calcular min/max diretamente e dividir,
    ordena uma cópia para localizar os extremos e então mapeia cada elemento
    via interpolação (x - lo) / (hi - lo), preservando a ordem original.
    """
    if len(numbers) == 0:
        return []

    ordered = sorted(numbers)
    lo = ordered[0]
    hi = ordered[-1]
    span = hi - lo

    if span == 0:
        # Todos os valores iguais: nenhum intervalo para escalar.
        return [0.0 for _ in numbers]

    return [(x - lo) / span for x in numbers]
