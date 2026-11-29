def intersection(interval1, interval2):
    # Estratégia alternativa: calcula o comprimento da interseção
    # como (min(ends) - max(starts) + 1) e verifica primalidade por
    # divisão por ímpares até a raiz quadrada, tratando 0 e 1 como não primos.

    start1, end1 = interval1
    start2, end2 = interval2

    lo = max(start1, start2)
    hi = min(end1, end2)

    # Intervalos fechados: interseção vazia quando lo > hi
    if lo > hi:
        return "NO"

    length = hi - lo + 1

    def is_prime(n):
        if n < 2:
            return False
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

    return "YES" if is_prime(length) else "NO"
