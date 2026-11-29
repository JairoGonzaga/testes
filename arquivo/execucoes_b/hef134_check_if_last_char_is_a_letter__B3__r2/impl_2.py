def check_if_last_char_is_a_letter(txt):
    # Estratégia alternativa: decompor por split em espaços e inspecionar
    # a última "palavra" da string, em vez de olhar diretamente o último caractere.
    if not txt:
        return False
    # Se a string termina com espaço, o último caractere não é letra.
    if txt[-1] == " ":
        return False
    last_token = txt.split(" ")[-1]
    # O último caractere deve ser alfabético e o token final deve ter tamanho 1
    # (ou seja, a letra não faz parte de uma palavra maior).
    return len(last_token) == 1 and last_token.isalpha()
