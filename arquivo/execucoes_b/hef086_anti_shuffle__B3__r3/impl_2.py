def anti_shuffle(s):
    # Estratégia alternativa: processar caractere a caractere, acumulando
    # "palavras" (sequências de não-espaços) e ordenando cada uma ao fechar.
    # Espaços são preservados exatamente como estão, na mesma ordem.
    resultado = []
    palavra = []

    def fechar_palavra():
        if palavra:
            resultado.append(''.join(sorted(palavra)))
            palavra.clear()

    for ch in s:
        if ch == ' ':
            fechar_palavra()
            resultado.append(' ')
        else:
            palavra.append(ch)
    fechar_palavra()

    return ''.join(resultado)
