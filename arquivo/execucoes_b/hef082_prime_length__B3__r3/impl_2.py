def prime_length(string):
    """Return True if len(string) is a prime number, False otherwise.

    Uses a different strategy than trial division by all integers: it
    checks the length against the precomputed set of primes via a sieve
    of Eratosthenes built lazily up to the required bound.
    """

    def _is_prime_by_sieve(n):
        # n is a non-negative integer length
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        # Sieve of Eratosthenes up to n (odd-only bookkeeping is unnecessary
        # for correctness; a plain sieve keeps the logic clear).
        sieve = bytearray([1]) * (n + 1)
        sieve[0] = 0
        sieve[1] = 0
        p = 2
        while p * p <= n:
            if sieve[p]:
                sieve[p * p::p] = bytearray(len(range(p * p, n + 1, p)))
            p += 1
        return bool(sieve[n])

    return _is_prime_by_sieve(len(string))
