def intersection(interval1, interval2):
    # Estratégia alternativa: calcula o comprimento da interseção via
    # max/min das bordas e verifica primalidade por divisão até a raiz quadrada.
    def _is_prime(n):
        if n < 2:
            return False
        if n in (2, 3):
            return True
        if n % 2 == 0 or n % 3 == 0:
            return False
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True

    start = max(interval1[0], interval2[0])
    end = min(interval1[1], interval2[1])

    # Sem interseção (inclui intervalos que apenas se tocam em um ponto
    # se a regra tratar comprimento zero como não primo — 0 não é primo).
    if start > end:
        return "NO"

    # Comprimento da interseção: end - start (conforme os exemplos da docstring,
    # (2,3) tem comprimento 1).
    length = end - start

    return "YES" if _is_prime(length) else "NO"
