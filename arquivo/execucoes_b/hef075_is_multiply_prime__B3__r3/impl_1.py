def is_multiply_prime(a):
    """Returns True if a is the product of exactly 3 prime numbers (with multiplicity),
    False otherwise. Assumes a < 100."""

    def is_prime(n):
        if n < 2:
            return False
        for d in range(2, int(n ** 0.5) + 1):
            if n % d == 0:
                return False
        return True

    count = 0
    remaining = a
    for p in range(2, remaining + 1):
        while remaining % p == 0 and is_prime(p):
            remaining //= p
            count += 1
    return count == 3 and remaining == 1
