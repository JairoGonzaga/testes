import re


def is_bored(S):
    """
    Conta quantas frases (delimitadas por '.', '?' ou '!') começam com a
    palavra "I". Retorna um inteiro.
    """
    count = 0
    for sentence in re.split(r'[.?!]', S):
        words = sentence.split()
        if words and words[0] == "I":
            count += 1
    return count
