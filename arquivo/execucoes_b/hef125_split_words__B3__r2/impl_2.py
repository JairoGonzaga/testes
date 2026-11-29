def split_words(txt):
    # Estratégia alternativa: decomposição por classificação de caracteres
    # em vez de str.split() / str.count() diretos.
    if any(c.isspace() for c in txt):
        # Divide em sequências de não-espaços, descartando vazios
        words = []
        current = []
        for c in txt:
            if c.isspace():
                if current:
                    words.append("".join(current))
                    current = []
            else:
                current.append(c)
        if current:
            words.append("".join(current))
        return words

    if ',' in txt:
        parts = []
        current = []
        for c in txt:
            if c == ',':
                parts.append("".join(current))
                current = []
            else:
                current.append(c)
        parts.append("".join(current))
        return parts

    # Sem espaços e sem vírgulas: conta letras minúsculas de ordem ímpar
    # (ord('a') = 0, ..., ord('z') = 25).
    count = 0
    for c in txt:
        if 'a' <= c <= 'z' and (ord(c) - ord('a')) % 2 == 1:
            count += 1
    return count
