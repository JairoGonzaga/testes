def fizz_buzz(n: int):
    # Abordagem alternativa: iterar sobre os múltiplos de 11 e de 13 diretamente,
    # usando um conjunto para evitar contar duas vezes os múltiplos de 143 (11*13).
    def count_sevens(x: int) -> int:
        return str(x).count("7")

    if n <= 0:
        return 0

    multiples = set(range(0, n, 11)) | set(range(0, n, 13))
    total = 0
    for m in multiples:
        total += count_sevens(m)
    return total
