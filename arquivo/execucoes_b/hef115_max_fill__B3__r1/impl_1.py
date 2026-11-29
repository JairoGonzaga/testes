import math


def max_fill(grid, capacity):
    """
    Count the number of bucket lowerings needed to empty all wells.

    Each row is a well; each 1 is a unit of water. A bucket of the given
    capacity extracts up to `capacity` units per lowering. The total number
    of lowerings is the sum over rows of ceil(water_in_row / capacity).
    """
    total = 0
    for row in grid:
        units = sum(row)
        total += math.ceil(units / capacity)
    return total
