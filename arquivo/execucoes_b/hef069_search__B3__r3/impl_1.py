from collections import Counter


def search(lst):
    counts = Counter(lst)
    best = -1
    for value, freq in counts.items():
        if value > 0 and freq >= value and value > best:
            best = value
    return best
