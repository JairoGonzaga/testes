def odd_count(lst):
    result = []
    for s in lst:
        n = sum(1 for ch in s if int(ch) % 2 == 1)
        result.append(
            f"the number of odd elements {n}n the str{n}ng {n} of the {n}nput."
        )
    return result
