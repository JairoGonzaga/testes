def fizz_buzz(n: int):
    # Estratégia alternativa: contar dígitos '7' via soma sobre múltiplos.
    # Múltiplos de 11 ou 13 abaixo de n = união dos dois conjuntos de múltiplos.
    def count_sevens(x: int) -> int:
        total = 0
        while x > 0:
            if x % 10 == 7:
                total += 1
            x //= 10
        return total

    if n <= 0:
        return 0

    total = 0
    # Múltiplos de 11
    for m in range(0, n, 11):
        total += count_sevens(m)
    # Múltiplos de 13 que NÃO são múltiplos de 11 (evita dupla contagem)
    for m in range(0, n, 13):
        if m % 11 != 0:
            total += count_sevens(m)
    return total
