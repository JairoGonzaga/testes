def encrypt(s):
    # Rotação do alfabeto em 2*2 = 4 posições, aplicada via tabela de tradução.
    # Estratégia diferente: constrói a tabela a partir de dois alfabetos
    # (minúsculo e maiúsculo) e usa str.translate.
    shift = 2 * 2
    lower = "abcdefghijklmnopqrstuvwxyz"
    upper = lower.upper()
    rotated_lower = lower[shift:] + lower[:shift]
    rotated_upper = upper[shift:] + upper[:shift]
    table = str.maketrans(lower + upper, rotated_lower + rotated_upper)
    return s.translate(table)
