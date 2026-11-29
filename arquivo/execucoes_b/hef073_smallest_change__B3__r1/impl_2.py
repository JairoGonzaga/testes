def smallest_change(arr):
    """
    Minimum number of single-element changes needed to make arr a palindrome.

    Alternative strategy: instead of comparing mirrored pairs directly with a
    two-pointer loop, we pair the sequence with its reverse and count the
    positions where the two sequences disagree, then halve the count. Each
    mismatched mirror pair contributes exactly two mismatched positions
    (one on each side), so the halved count equals the number of pairs
    requiring a change.
    """
    reversed_arr = list(reversed(arr))
    mismatches = sum(1 for a, b in zip(arr, reversed_arr) if a != b)
    return mismatches // 2
