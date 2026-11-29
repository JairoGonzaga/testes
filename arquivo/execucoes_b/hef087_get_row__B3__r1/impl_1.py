def get_row(lst, x):
    result = []
    for row_idx, row in enumerate(lst):
        row_coords = []
        for col_idx, value in enumerate(row):
            if value == x:
                row_coords.append((row_idx, col_idx))
        row_coords.sort(key=lambda coord: coord[1], reverse=True)
        result.extend(row_coords)
    return result
