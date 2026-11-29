def starts_one_ends(n):
    """
    Given a positive integer n, return the count of the numbers of n-digit
    positive integers that start or end with 1.
    """
    if n == 1:
        # The only 1-digit positive integer that starts or ends with 1 is 1 itself.
        return 1
    # Numbers starting with 1: 10^(n-1) .. 2*10^(n-1) - 1 -> 10^(n-1) numbers.
    # Numbers ending with 1: (9 * 10^(n-2)) choices for leading digit (1-9)
    # times 10^(n-2) choices for middle digits -> 9 * 10^(n-2) * ... ; equivalently
    # the count is 9 * 10^(n-2) for the leading-digit choices and 1 fixed last digit.
    # Overlap (starts AND ends with 1): 10^(n-2) numbers.
    starts_with_one = 10 ** (n - 1)
    ends_with_one = 9 * 10 ** (n - 2)
    both = 10 ** (n - 2)
    return starts_with_one + ends_with_one - both
