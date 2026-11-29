def will_it_fly(q, w):
    '''
    Returns True if q is a palindromic list and the sum of its elements
    is less than or equal to w; otherwise returns False.
    '''
    is_balanced = q == q[::-1]
    within_weight = sum(q) <= w
    return is_balanced and within_weight
