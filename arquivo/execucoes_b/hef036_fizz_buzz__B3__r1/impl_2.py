def fizz_buzz(n: int):
    # Estratégia alternativa: gerar os múltiplos de 11 e de 13 separadamente,
    # unir sem repetição (conjunto) e contar os dígitos '7' de cada inteiro.
    if n <= 0:
        return 0

    multiplos = set(range(0, n, 11)) | set(range(0, n, 13))
    # 0 não contribui com dígito 7, então a presença dele não altera o resultado.
    return sum(str(m).count("7") for m in multiplos)
