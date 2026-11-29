def odd_count(lst):
    """Given a list of strings, where each string consists of only digits, return a list.
    Each element i of the output should be "the number of odd elements in the
    string i of the input." where all the i's should be replaced by the number
    of odd digits in the i'th string of the input.
    """
    template = "the number of odd elements Xn the str X ng X of the Xnput."
    result = []
    for s in lst:
        count = sum(1 for ch in s if int(ch) % 2 == 1)
        result.append(template.replace("X", str(count)))
    return result
