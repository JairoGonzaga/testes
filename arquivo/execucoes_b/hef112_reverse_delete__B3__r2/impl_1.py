def reverse_delete(s, c):
    """
    Remove de `s` todos os caracteres que aparecem em `c` e verifica
    se o resultado é um palíndromo.

    Retorna uma tupla (string_resultante, bool).
    """
    resultado = "".join(ch for ch in s if ch not in c)
    return (resultado, resultado == resultado[::-1])
