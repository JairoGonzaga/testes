def decode_shift(s: str):
    # Estratégia alternativa: mapear via tabela de tradução construída a partir
    # da inversa do deslocamento de 5 posições (em vez de aritmética modular direta).
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    shifted = alphabet[5:] + alphabet[:5]  # como cada letra foi deslocada em +5
    table = str.maketrans(shifted, alphabet)
    return s.translate(table)
