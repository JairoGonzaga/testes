def reverse_delete(s, c):
    # Estratégia alternativa: constrói um conjunto de caracteres a remover,
    # filtra via índices com uma compreensão de conjunto de posições mantidas
    # e verifica palíndromo comparando a sequência com seu espelhamento por índice.
    remover = set(c)
    mantidos = [i for i, ch in enumerate(s) if ch not in remover]
    resultado = "".join(s[i] for i in mantidos)

    def _eh_palindromo(texto):
        n = len(texto)
        return all(texto[i] == texto[n - 1 - i] for i in range(n // 2))

    return (resultado, _eh_palindromo(resultado))
