def double_the_difference(lst):
    '''
    Given a list of numbers, return the sum of squares of the numbers
    in the list that are odd. Ignore numbers that are negative or not integers.
    '''
    total = 0
    for x in lst:
        if isinstance(x, bool) or not isinstance(x, int):
            continue
        if x < 0:
            continue
        if x % 2 == 1:
            total += x * x
    return total
