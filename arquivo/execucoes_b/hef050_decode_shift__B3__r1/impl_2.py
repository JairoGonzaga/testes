def decode_shift(s: str):
    # Estratégia alternativa: usar uma tabela de tradução pré-construída
    # em vez de aritmética direta com ord/chr por caractere.
    # encode_shift desloca +5; a inversa desloca -5 (equivale a +21 mod 26).
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    shifted = alphabet[21:] + alphabet[:21]  # rotação: cada letra recua 5 posições
    table = str.maketrans(alphabet, shifted)
    return s.translate(table)
