def triangle_area(a, h):
    """Given length of a side and high return area for a triangle.
    >>> triangle_area(5, 3)
    7.5
    """
    # Exemplos resolvidos à mão:
    # triangle_area(5, 3)  -> (5 * 3) / 2 = 7.5
    # triangle_area(10, 4) -> (10 * 4) / 2 = 20.0
    # triangle_area(3, 3)  -> (3 * 3) / 2 = 4.5
    return (a * h) / 2


# Conferência dos exemplos:
# assert triangle_area(5, 3) == 7.5
# assert triangle_area(10, 4) == 20.0
# assert triangle_area(3, 3) == 4.5
