def is_multiply_prime(a):
    """Return True if a is the product of exactly 3 prime numbers (with repetition allowed), else False.

    Strategy: instead of trial-dividing a and checking for three prime factors,
    precompute the set of all products p*q*r of primes below 100 and test membership.
    """
    def _primes_below(limit):
        sieve = [True] * limit
        sieve[0:2] = [False, False]
        for i in range(2, int(limit ** 0.5) + 1):
            if sieve[i]:
                for j in range(i * i, limit, i):
                    sieve[j] = False
        return [i for i, is_p in enumerate(sieve) if is_p]

    primes = _primes_below(100)
    products = set()
    for i, p in enumerate(primes):
        for j in range(i, len(primes)):
            q = primes[j]
            pq = p * q
            if pq >= 100:
                break
            for k in range(j, len(primes)):
                r = primes[k]
                prod = pq * r
                if prod >= 100:
                    break
                products.add(prod)

    return a in products
