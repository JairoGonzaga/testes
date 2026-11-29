def skjkasdkd(lst):
    def is_prime(n):
        if n < 2:
            return False
        # Testa divisores ímpares a partir de 3 em vez da varredura direta de 2..n-1
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        d = 3
        while d * d <= n:
            if n % d == 0:
                return False
            d += 2
        return True

    # Ordena em ordem decrescente e percorre até encontrar o primeiro primo
    for value in sorted(lst, reverse=True):
        if is_prime(value):
            return sum(int(ch) for ch in str(value))
    return 0
