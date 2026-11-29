def check_if_last_char_is_a_letter(txt):
    # Estratégia alternativa: decompor a string em "palavras" via split(' ')
    # e analisar o último segmento não vazio do split original (sem strip),
    # verificando se ele é exatamente um caractere alfabético.
    if not isinstance(txt, str) or txt == "":
        return False

    # Se a string termina com espaço, a última "palavra" é vazia -> o último
    # caractere é espaço, não letra.
    parts = txt.split(" ")
    last_part = parts[-1]

    # A última parte precisa ter exatamente 1 caractere e ser alfabética,
    # e precisa existir ao menos um separador antes dela (ou seja, não faz
    # parte de uma palavra maior).
    if len(last_part) != 1:
        return False
    if len(parts) == 1:
        # Caso sem espaços: o único caractere faz parte de uma "palavra" só se
        # for a própria string inteira; ainda assim, pela regra, a letra
        # isolada não é parte de palavra com outras letras.
        return last_part.isalpha()

    return last_part.isalpha()
