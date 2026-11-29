def count_upper(s):
    """
    Given a string s, count the number of uppercase vowels in even indices.

    For example:
    count_upper('aBCdEf') returns 1
    count_upper('abcdefg') returns 0
    count_upper('dBBE') returns 0
    """
    # Estratégia alternativa: fatiamento com passo 2 (índices pares),
    # seguido de contagem por pertinência em um conjunto de vogais maiúsculas.
    uppercase_vowels = frozenset("AEIOU")
    return sum(1 for ch in s[::2] if ch in uppercase_vowels)
