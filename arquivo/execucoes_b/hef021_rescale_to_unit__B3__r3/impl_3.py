from typing import List


def rescale_to_unit(numbers: List[float]) -> List[float]:
    """ Given list of numbers (of at least two elements), apply a linear transform to that list,
    such that the smallest number will become 0 and the largest will become 1
    >>> rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0])
    [0.0, 0.25, 0.5, 0.75, 1.0]
    """
    # Exemplos resolvidos à mão:
    # [1.0, 2.0, 3.0, 4.0, 5.0]: min=1, max=5, amplitude=4
    #   (x - 1) / 4 -> [0.0, 0.25, 0.5, 0.75, 1.0]
    # [10.0, 20.0]: min=10, max=20, amplitude=10
    #   -> [0.0, 1.0]
    # [-2.0, 0.0, 2.0]: min=-2, max=2, amplitude=4
    #   -> [0.0, 0.5, 1.0]
    lo = min(numbers)
    hi = max(numbers)
    span = hi - lo
    return [(x - lo) / span for x in numbers]
