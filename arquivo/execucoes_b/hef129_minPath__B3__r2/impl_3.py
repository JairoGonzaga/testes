def minPath(grid, k):
    n = len(grid)
    # Localiza a célula que contém o valor 1 (única, pois valores são distintos)
    r, c = 0, 0
    for i in range(n):
        for j in range(n):
            if grid[i][j] == 1:
                r, c = i, j

    result = [grid[r][c]]
    for _ in range(k - 1):
        best = None
        best_pos = None
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n:
                if best is None or grid[nr][nc] < best:
                    best = grid[nr][nc]
                    best_pos = (nr, nc)
        result.append(best)
        r, c = best_pos
    return result
