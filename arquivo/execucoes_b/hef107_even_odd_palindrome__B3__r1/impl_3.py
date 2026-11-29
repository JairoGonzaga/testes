# Resolução manual dos exemplos:
#
# Exemplo 1: n = 3
#   Palíndromos em [1, 3]: 1, 2, 3
#   Pares: 2 -> 1 número; Ímpares: 1, 3 -> 2 números
#   Resultado esperado: (1, 2)
#
# Exemplo 2: n = 12
#   Palíndromos em [1, 12]: 1, 2, 3, 4, 5, 6, 7, 8, 9, 11
#   Pares: 2, 4, 6, 8 -> 4 números; Ímpares: 1, 3, 5, 7, 9, 11 -> 6 números
#   Resultado esperado: (4, 6)
#
# Exemplo 3: n = 10
#   Palíndromos em [1, 10]: 1, 2, 3, 4, 5, 6, 7, 8, 9
#   Pares: 2, 4, 6, 8 -> 4; Ímpares: 1, 3, 5, 7, 9 -> 5
#   Resultado esperado: (4, 5)


def _is_palindrome(x):
    s = str(x)
    return s == s[::-1]


def even_odd_palindrome(n):
    """
    Retorna uma tupla (pares, ímpares) com a quantidade de palíndromos
    inteiros no intervalo [1, n].
    """
    even_count = 0
    odd_count = 0
    for i in range(1, n + 1):
        if _is_palindrome(i):
            if i % 2 == 0:
                even_count += 1
            else:
                odd_count += 1
    return (even_count, odd_count)
