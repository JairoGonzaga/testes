def exchange(lst1, lst2):
    """Return "YES" if elements can be exchanged between lst1 and lst2 so that
    all elements of lst1 are even, otherwise return "NO".

    Since there is no limit on exchanges, the number of odd elements in lst1
    must be coverable by the number of even elements in lst2.
    """
    odd_in_lst1 = sum(1 for x in lst1 if x % 2 != 0)
    even_in_lst2 = sum(1 for x in lst2 if x % 2 == 0)
    return "YES" if even_in_lst2 >= odd_in_lst1 else "NO"
