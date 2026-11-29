def skjkasdkd(lst):
    def is_prime(n):
        if n < 2:
            return False
        if n < 4:
            return True
        if n % 2 == 0 or n % 3 == 0:
            return False
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True

    def digit_sum(n):
        return sum(int(d) for d in str(n))

    primes = filter(is_prime, lst)
    largest = max(primes, default=None)
    if largest is None:
        return 0
    return digit_sum(largest)
