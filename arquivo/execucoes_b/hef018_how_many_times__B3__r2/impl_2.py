def how_many_times(string: str, substring: str) -> int:
    """Count overlapping occurrences of substring in string.

    Uses a different strategy than the obvious slicing loop: it iterates
    over every starting index and uses str.startswith with an offset,
    counting each match (overlaps included). An empty substring yields 0,
    as does an empty string.
    """
    if not string or not substring:
        return 0

    n = len(string)
    m = len(substring)
    count = 0
    for start in range(n - m + 1):
        if string.startswith(substring, start):
            count += 1
    return count
