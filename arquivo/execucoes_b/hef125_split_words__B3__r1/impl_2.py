def split_words(txt):
    # Estratégia alternativa: decomposição por classificação de caracteres
    # em vez de str.split() direto.
    if any(c.isspace() for c in txt):
        # Divide em espaços em branco, descartando fragmentos vazios
        palavras = []
        atual = []
        for c in txt:
            if c.isspace():
                if atual:
                    palavras.append(''.join(atual))
                    atual = []
            else:
                atual.append(c)
        if atual:
            palavras.append(''.join(atual))
        return palavras

    if ',' in txt:
        return txt.split(',')

    # Conta letras minúsculas de ordem ímpar (a=0, b=1, ..., z=25)
    return sum(
        1
        for c in txt
        if 'a' <= c <= 'z' and (ord(c) - ord('a')) % 2 == 1
    )
