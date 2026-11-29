def count_up_to(n):
    """Return a list of the prime numbers strictly less than n."""
    primes = []
    for candidate in range(2, n):
        is_prime = True
        for divisor in range(2, int(candidate ** 0.5) + 1):
            if candidate % divisor == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(candidate)
    return primes
