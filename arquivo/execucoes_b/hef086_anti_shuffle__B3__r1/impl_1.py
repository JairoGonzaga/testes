def anti_shuffle(s):
    """
    Ordena os caracteres de cada palavra (separada por espaço) em ordem
    crescente de valor ASCII, mantendo a ordem das palavras e os espaços.
    """
    partes = s.split(' ')
    resultado = [''.join(sorted(parte)) for parte in partes]
    return ' '.join(resultado)
