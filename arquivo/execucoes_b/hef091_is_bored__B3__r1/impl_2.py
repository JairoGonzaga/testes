import re


def is_bored(S):
    # Estratégia alternativa: dividir a string em sentenças usando uma
    # expressão regular que captura o conteúdo entre delimitadores,
    # depois contar as sentenças cujo primeiro token é exatamente "I".
    sentences = re.split(r'[.?!]', S)
    count = 0
    for sentence in sentences:
        tokens = sentence.split()
        if tokens and tokens[0] == "I":
            count += 1
    return count
