def reverse_delete(s, c):
    """Remove de s todos os caracteres presentes em c e verifica se o resultado
    é palíndromo. Retorna uma tupla (resultado, is_palindrome)."""
    resultado = "".join(ch for ch in s if ch not in c)
    return (resultado, resultado == resultado[::-1])
