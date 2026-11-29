def anti_shuffle(s):
    # Divide preservando espaços exatamente como estão: split(' ') mantém
    # strings vazias para espaços consecutivos, preservando a estrutura.
    partes = s.split(' ')
    resultado = []
    for parte in partes:
        # Ordena os caracteres de cada "palavra" pelo valor ASCII/Unicode.
        resultado.append(''.join(sorted(parte)))
    # Rejunta com o mesmo separador, mantendo a ordem das palavras e espaços.
    return ' '.join(resultado)
