def is_multiply_prime(a):
    """Return True if a is the product of exactly 3 prime numbers (with repetition allowed), else False.

    Strategy: instead of trial-dividing a directly, enumerate all primes below 100
    and count how many prime factors (with multiplicity) a has by repeatedly
    dividing out primes from the list. The number is a product of three primes
    iff, after removing exactly three prime factors, the remainder is 1.
    """
    if not isinstance(a, int) or isinstance(a, bool):
        return False
    if a < 2 or a >= 100:
        return False

    # Primes below 100, generated via a simple sieve.
    sieve = [True] * 100
    sieve[0] = sieve[1] = False
    for i in range(2, 100):
        if sieve[i]:
            for j in range(i * i, 100, i):
                sieve[j] = False
    primes = [p for p in range(2, 100) if sieve[p]]

    remaining = a
    count = 0
    for p in primes:
        while remaining % p == 0:
            remaining //= p
            count += 1
            if count > 3:
                return False
    return remaining == 1 and count == 3
