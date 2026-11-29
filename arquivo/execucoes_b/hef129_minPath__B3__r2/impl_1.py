def minPath(grid, k):
    n = len(grid)

    # Neighbor offsets (up, down, left, right); cells must stay on the grid.
    def neighbors(r, c):
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n:
                yield nr, nc

    # Lexicographically smallest path of length `length` starting at (r, c).
    # best[(r, c, length)] = list of values, minimal lexicographically.
    memo = {}

    def best_from(r, c, length):
        key = (r, c, length)
        if key in memo:
            return memo[key]
        if length == 1:
            result = [grid[r][c]]
        else:
            candidates = None
            for nr, nc in neighbors(r, c):
                sub = best_from(nr, nc, length - 1)
                if candidates is None or sub < candidates:
                    candidates = sub
            result = [grid[r][c]] + candidates
        memo[key] = result
        return result

    overall = None
    for r in range(n):
        for c in range(n):
            path = best_from(r, c, k)
            if overall is None or path < overall:
                overall = path
    return overall
