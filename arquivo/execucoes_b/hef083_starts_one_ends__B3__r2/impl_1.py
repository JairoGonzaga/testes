def starts_one_ends(n):
    """
    Given a positive integer n, return the count of the numbers of n-digit
    positive integers that start or end with 1.
    """
    if n == 1:
        # The only 1-digit positive integer that starts or ends with 1 is 1 itself.
        return 1
    # Numbers starting with 1: 10^(n-1) .. 2*10^(n-1) - 1 -> 10^(n-1) numbers.
    # Numbers ending with 1: 10^(n-1) .. 10^n - 1 with last digit 1 -> 9 * 10^(n-2) numbers.
    # Numbers both starting and ending with 1: 10^(n-2) numbers (for n >= 2).
    starts = 10 ** (n - 1)
    ends = 9 * 10 ** (n - 2)
    both = 10 ** (n - 2)
    return starts + ends - both
