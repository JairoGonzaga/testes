def intersection(interval1, interval2):
    def _is_prime(n):
        # Primo: inteiro > 1 sem divisores além de 1 e de si mesmo.
        if n < 2:
            return False
        if n < 4:
            return True
        if n % 2 == 0 or n % 3 == 0:
            return False
        # Testa divisores da forma 6k ± 1 até sqrt(n).
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True

    # Interseção de intervalos fechados: [max(starts), min(ends)].
    lo = max(interval1[0], interval2[0])
    hi = min(interval1[1], interval2[1])

    # Sem interseção quando o início supera o fim.
    if lo > hi:
        return "NO"

    # Comprimento da interseção: para inteiros fechados, hi - lo + 1 pontos,
    # mas a regra usa o comprimento hi - lo (exemplo: (2,3) tem comprimento 1).
    length = hi - lo

    return "YES" if _is_prime(length) else "NO"
