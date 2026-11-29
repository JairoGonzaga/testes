def x_or_y(n, x, y):
    # Estratégia alternativa: em vez de checar divisores até sqrt(n),
    # usamos um crivo de Eratóstenes limitado a n e verificamos se n
    # está marcado como primo. Para n < 2 nenhum primo existe.
    def _is_prime_by_sieve(num):
        if num < 2:
            return False
        marks = [True] * (num + 1)
        marks[0] = False
        marks[1] = False
        p = 2
        while p * p <= num:
            if marks[p]:
                for multiple in range(p * p, num + 1, p):
                    marks[multiple] = False
            p += 1
        return marks[num]

    return x if _is_prime_by_sieve(n) else y
