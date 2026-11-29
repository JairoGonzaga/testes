import math


def max_fill(grid, capacity):
    """
    Each row is a well; each 1 is a unit of water. Each bucket extracts up to
    `capacity` units per lowering. Return the total number of lowerings needed
    to empty all wells.

    Worked examples (by hand):
    - Example 1: capacity 1, total water = 1+1+1+1+1+1+1 = 6 ones -> 6 lowerings.
      Row sums: [1, 1, 4] -> ceil(1/1)+ceil(1/1)+ceil(4/1) = 1+1+4 = 6. OK.
    - Example 2: capacity 2, row sums: [2, 0, 4, 3]
      -> ceil(2/2)+ceil(0/2)+ceil(4/2)+ceil(3/2) = 1+0+2+2 = 5. OK.
    - Example 3: capacity 5, row sums: [0, 0] -> 0. OK.

    Each well is emptied independently, so the answer is the sum over rows of
    ceil(row_sum / capacity).
    """
    total = 0
    for row in grid:
        water = sum(row)
        total += math.ceil(water / capacity)
    return total
