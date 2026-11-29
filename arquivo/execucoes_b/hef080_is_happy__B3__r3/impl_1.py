def is_happy(s):
    """Retorna True se a string tiver comprimento >= 3 e cada 3 letras
    consecutivas forem distintas entre si; caso contrário, False."""
    if len(s) < 3:
        return False
    for i in range(len(s) - 2):
        a, b, c = s[i], s[i + 1], s[i + 2]
        if a == b or b == c or a == c:
            return False
    return True
