def count_up_to(n):
    """Retorna a lista dos primeiros números primos estritamente menores que n."""
    primes = []
    candidate = 2
    while candidate < n:
        is_prime = True
        divisor = 2
        while divisor * divisor <= candidate:
            if candidate % divisor == 0:
                is_prime = False
                break
            divisor += 1
        if is_prime:
            primes.append(candidate)
        candidate += 1
    return primes
