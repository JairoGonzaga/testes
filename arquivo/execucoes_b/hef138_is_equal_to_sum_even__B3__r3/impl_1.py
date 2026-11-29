def is_equal_to_sum_even(n):
    """Evaluate whether the given number n can be written as the sum of exactly 4 positive even numbers"""
    # The smallest sum of 4 positive even numbers is 2+2+2+2 = 8.
    # Any sum of 4 even numbers is even, so n must be even and at least 8.
    return n >= 8 and n % 2 == 0
