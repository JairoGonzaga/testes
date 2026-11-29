def odd_count(lst):
    result = []
    for s in lst:
        n = sum(1 for ch in s if int(ch) % 2 == 1)
        result.append(
            "the number of odd elements {0}n the str{0}ng {0} of the {0}nput.".format(n)
        )
    return result
