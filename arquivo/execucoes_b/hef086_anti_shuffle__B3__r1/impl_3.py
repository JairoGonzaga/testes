def anti_shuffle(s):
    # Divide preservando espaços: split(' ') mantém espaços vazios e a ordem.
    partes = s.split(' ')
    # Cada parte (palavra) tem seus caracteres ordenados por valor ASCII/Unicode.
    resultado = [''.join(sorted(parte)) for parte in partes]
    # Rejunta com o mesmo separador, preservando espaços e a ordem das palavras.
    return ' '.join(resultado)
