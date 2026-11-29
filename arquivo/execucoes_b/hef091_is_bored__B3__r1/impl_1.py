import re


def is_bored(S):
    """
    Conta quantas frases começam com a palavra "I".
    Frases são delimitadas por '.', '?' ou '!'.
    """
    count = 0
    for sentence in re.split(r'[.?!]', S):
        words = sentence.split()
        if words and words[0] == "I":
            count += 1
    return count
