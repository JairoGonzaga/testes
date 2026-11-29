def count_up_to(n):
    # Estratégia diferente do crivo tradicional: geramos primos por
    # "eliminação por divisão" usando a propriedade de que todo primo > 3
    # é da forma 6k±1. Verificamos candidatos apenas nessas formas.
    def _is_prime(m):
        if m < 2:
            return False
        if m in (2, 3):
            return True
        if m % 2 == 0 or m % 3 == 0:
            return False
        i = 5
        while i * i <= m:
            if m % i == 0 or m % (i + 2) == 0:
                return False
            i += 6
        return True

    result = []
    if n <= 2:
        return result
    result.append(2)
    if n <= 3:
        return result
    result.append(3)
    k = 1
    while True:
        for c in (6 * k - 1, 6 * k + 1):
            if c >= n:
                return result
            if _is_prime(c):
                result.append(c)
        k += 1
