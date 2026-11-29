def will_it_fly(q, w):
    '''
    Returns True if q is a palindromic list and sum(q) <= w, False otherwise.
    '''
    is_balanced = list(q) == list(reversed(q))
    is_light_enough = sum(q) <= w
    return is_balanced and is_light_enough
