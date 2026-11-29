def anti_shuffle(s):
    """
    Substitui cada palavra (sequências de caracteres separadas por espaço)
    pelos seus caracteres ordenados em ordem crescente de valor ASCII.
    Espaços e a ordem das palavras são preservados.
    """
    partes = s.split(' ')
    ordenadas = [''.join(sorted(parte)) for parte in partes]
    return ' '.join(ordenadas)
