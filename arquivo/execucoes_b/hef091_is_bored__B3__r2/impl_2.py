import re


def is_bored(S):
    # Estratégia alternativa: divide o texto em sentenças usando regex
    # que captura cada trecho até um delimitador ('.', '?', '!') ou fim
    # da string, e então verifica se a sentença (sem espaços à esquerda)
    # começa com a palavra "I" seguida de fronteira de palavra.
    sentences = re.split(r'[.?!]', S)
    count = 0
    for sentence in sentences:
        stripped = sentence.lstrip()
        if re.match(r'I(?![A-Za-z0-9_])', stripped):
            count += 1
    return count
