def anti_shuffle(s):
    partes = s.split(' ')
    resultado = [''.join(sorted(parte)) for parte in partes]
    return ' '.join(resultado)
