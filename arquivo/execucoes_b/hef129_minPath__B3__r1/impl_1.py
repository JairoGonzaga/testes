def minPath(grid, k):
    n = len(grid)

    # Neighbors of a cell (r, c): cells sharing an edge, staying inside the grid.
    def neighbors(r, c):
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n:
                yield nr, nc

    # best[r][c] = lexicographically smallest list of length `length`
    # that starts at cell (r, c) (values only), built bottom-up by length.
    best = [[[grid[r][c]] for c in range(n)] for r in range(n)]

    for length in range(2, k + 1):
        new_best = [[None] * n for _ in range(n)]
        for r in range(n):
            for c in range(n):
                candidate = None
                for nr, nc in neighbors(r, c):
                    path = best[nr][nc]
                    if candidate is None or path < candidate:
                        candidate = path
                new_best[r][c] = [grid[r][c]] + candidate
        best = new_best

    result = None
    for r in range(n):
        for c in range(n):
            if result is None or best[r][c] < result:
                result = best[r][c]
    return result
