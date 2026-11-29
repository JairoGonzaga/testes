def reverse_delete(s, c):
    # Estratégia alternativa: construir um conjunto de caracteres a remover
    # e filtrar via reconstrução por índices, verificando palíndromo comparando
    # a sequência com ela mesma invertida através de dois ponteiros.
    remover = frozenset(c)
    resultado = "".join(ch for ch in s if ch not in remover)

    def eh_palindromo(texto):
        esquerda, direita = 0, len(texto) - 1
        while esquerda < direita:
            if texto[esquerda] != texto[direita]:
                return False
            esquerda += 1
            direita -= 1
        return True

    return (resultado, eh_palindromo(resultado))
