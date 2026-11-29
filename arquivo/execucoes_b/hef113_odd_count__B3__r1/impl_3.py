def odd_count(lst):
    """Given a list of strings, where each string consists of only digits, return a list.
    Each element i of the output should be "the number of odd elements in the
    string i of the input." where all the i's should be replaced by the number
    of odd digits in the i'th string of the input.
    """
    result = []
    for s in lst:
        n = sum(1 for ch in s if ch in "13579")
        n_str = str(n)
        result.append(
            "the number of odd elements "
            + n_str
            + "n the str"
            + n_str
            + "ng "
            + n_str
            + " of the "
            + n_str
            + "nput."
        )
    return result
