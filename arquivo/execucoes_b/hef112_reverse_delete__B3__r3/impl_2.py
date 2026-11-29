def reverse_delete(s, c):
    # Estratégia diferente: construir o conjunto de caracteres a remover e
    # filtrar via expressão geradora sobre índices, depois verificar palíndromo
    # comparando a string com seu reverso por meio de pares simétricos.
    remover = frozenset(c)
    resultado = "".join(ch for ch in s if ch not in remover)

    def eh_palindromo(texto):
        n = len(texto)
        for i in range(n // 2):
            if texto[i] != texto[n - 1 - i]:
                return False
        return True

    return (resultado, eh_palindromo(resultado))
