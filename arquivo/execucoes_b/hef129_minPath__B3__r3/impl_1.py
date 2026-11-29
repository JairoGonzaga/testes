def minPath(grid, k):
    n = len(grid)

    # Neighbor offsets: up, down, left, right
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    # Find the cell holding the value 1 (the smallest value)
    start = None
    for r in range(n):
        for c in range(n):
            if grid[r][c] == 1:
                start = (r, c)
                break
        if start is not None:
            break

    # Dynamic programming over all cells: best[r][c] is the lexicographically
    # smallest list of length `length` of values that ends at cell (r, c).
    # Since every value is unique, the lexicographically minimal path is
    # determined greedily: at each step, extend with the smallest neighbor.
    # We therefore compute, for each length, the lexicographically smallest
    # sequence ending at every cell.
    best = [[[grid[r][c]] for c in range(n)] for r in range(n)]

    for _ in range(k - 1):
        new_best = [[None] * n for _ in range(n)]
        for r in range(n):
            for c in range(n):
                candidates = []
                for dr, dc in moves:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n:
                        candidates.append(best[nr][nc])
                # Smallest prefix among neighbors, then append current value
                new_best[r][c] = [grid[r][c]] + min(candidates)
        best = new_best

    # Overall minimum path of length k across all starting cells
    result = None
    for r in range(n):
        for c in range(n):
            if result is None or best[r][c] < result:
                result = best[r][c]

    return result
