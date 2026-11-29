def is_equal_to_sum_even(n):
    """Evaluate whether the given number n can be written as the sum of exactly 4 positive even numbers"""
    # Sum of 4 positive even numbers is even and at least 2+2+2+2 = 8.
    # Any even n >= 8 can be written as such a sum (add the excess to one term).
    return n >= 8 and n % 2 == 0
