from typing import List


def mean_absolute_deviation(numbers: List[float]) -> float:
    """ For a given list of input numbers, calculate Mean Absolute Deviation
    around the mean of this dataset.
    Mean Absolute Deviation is the average absolute difference between each
    element and a centerpoint (mean in this case):
    MAD = average | x - x_mean |
    >>> mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])
    1.0
    """
    # Estratégia alternativa: calcula a média via soma pareada (fold) e
    # o desvio médio via acumulação de (x - média) em um único laço.
    n = len(numbers)
    if n == 0:
        raise ValueError("mean_absolute_deviation requer ao menos um número")

    total = 0.0
    for x in numbers:
        total += x
    centro = total / n

    desvios = map(lambda x: abs(x - centro), numbers)
    soma_desvios = 0.0
    for d in desvios:
        soma_desvios += d
    return soma_desvios / n
