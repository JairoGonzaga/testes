def unique_digits(x):
    """Return a sorted list of all elements that have no even digit."""
    result = [n for n in x if all(int(d) % 2 == 1 for d in str(n))]
    return sorted(result)
