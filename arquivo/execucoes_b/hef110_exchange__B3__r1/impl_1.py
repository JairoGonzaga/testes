def exchange(lst1, lst2):
    """Return "YES" if lst1 can be made all even by exchanging elements with lst2, else "NO".

    Since there is no limit on the number of exchanges, lst1 can be made all even
    if and only if lst2 contains at least as many even numbers as lst1 has odd numbers.
    """
    odd_count = sum(1 for x in lst1 if x % 2 != 0)
    even_in_lst2 = sum(1 for x in lst2 if x % 2 == 0)
    return "YES" if even_in_lst2 >= odd_count else "NO"
