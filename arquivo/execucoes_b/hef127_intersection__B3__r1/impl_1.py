def intersection(interval1, interval2):
    start1, end1 = interval1
    start2, end2 = interval2

    # Intersection of two closed intervals
    start = max(start1, start2)
    end = min(end1, end2)

    # No intersection
    if start > end:
        return "NO"

    # Length of the closed intersection (inclusive of both endpoints)
    length = end - start + 1

    if length < 2:
        return "NO"

    # Primality check by trial division
    for divisor in range(2, int(length ** 0.5) + 1):
        if length % divisor == 0:
            return "NO"

    return "YES"
