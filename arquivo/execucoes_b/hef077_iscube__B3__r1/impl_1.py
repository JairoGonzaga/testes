def iscube(a):
    '''
    Write a function that takes an integer a and returns True
    if this ingeger is a cube of some integer number.
    Note: you may assume the input is always valid.
    '''
    if a == 0:
        return True
    root = round(abs(a) ** (1 / 3))
    for candidate in (root - 1, root, root + 1):
        if candidate ** 3 == abs(a):
            return True
    return False
