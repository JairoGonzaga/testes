def decode_shift(s: str):
    # Estratégia alternativa: tabela de tradução construída a partir do
    # alfabeto, em vez de aritmética direta sobre ordinais.
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    # Para decodificar, cada letra volta 5 posições (equivalente a +21 mod 26).
    decoding_table = {
        alphabet[i]: alphabet[(i - 5) % 26] for i in range(26)
    }
    return "".join(decoding_table.get(ch, ch) for ch in s)
