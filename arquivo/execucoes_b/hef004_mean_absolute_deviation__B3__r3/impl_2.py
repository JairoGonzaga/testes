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
    # Abordagem alternativa: decomposição via soma de deslocamentos em torno
    # da média, calculados por uma expressão generator com acumulação explícita.
    n = len(numbers)
    if n == 0:
        raise ValueError("mean_absolute_deviation requires at least one number")

    total = 0.0
    for value in numbers:
        total += value
    centre = total / n

    deviation_sum = 0.0
    for value in numbers:
        deviation_sum += abs(value - centre)

    return float(deviation_sum / n)
