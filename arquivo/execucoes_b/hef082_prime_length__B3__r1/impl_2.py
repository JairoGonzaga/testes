def prime_length(string):
    """Return True if len(string) is a prime number, False otherwise.

    Uses a different strategy from trial division by a direct sieve-style
    lookup: precompute primality via the Sieve of Eratosthenes up to the
    needed length, then query the table.
    """
    n = len(string)
    if n < 2:
        return False
    limit = n
    is_prime = [True] * (limit + 1)
    is_prime[0] = False
    is_prime[1] = False
    i = 2
    while i * i <= limit:
        if is_prime[i]:
            for multiple in range(i * i, limit + 1, i):
                is_prime[multiple] = False
        i += 1
    return bool(is_prime[n])
