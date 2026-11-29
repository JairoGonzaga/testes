import re


def is_bored(S):
    # Estratégia alternativa: dividir a string em sentenças usando regex
    # (mantendo o delimitador como separador), e então verificar se a
    # primeira palavra de cada sentença é exatamente "I".
    #
    # Sentenças são delimitadas por '.', '?' ou '!'. Após separar, descartamos
    # fragmentos vazios ou compostos apenas por espaços, pois não formam
    # sentenças.
    if not S:
        return 0

    fragments = re.split(r'[.?!]', S)
    count = 0
    for fragment in fragments:
        words = fragment.split()
        if words and words[0] == "I":
            count += 1
    return count
