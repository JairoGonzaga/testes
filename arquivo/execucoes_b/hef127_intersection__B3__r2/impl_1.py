def intersection(interval1, interval2):
    start = max(interval1[0], interval2[0])
    end = min(interval1[1], interval2[1])
    length = end - start

    if length < 1:
        return "NO"

    if length == 1:
        return "NO"

    for divisor in range(2, int(length ** 0.5) + 1):
        if length % divisor == 0:
            return "NO"

    return "YES"
