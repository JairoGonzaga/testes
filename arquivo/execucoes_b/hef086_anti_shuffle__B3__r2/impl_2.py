def anti_shuffle(s):
    # Estratégia alternativa: processar caractere a caractere, acumulando
    # uma "palavra" (sequência de caracteres não-espaço) e ordenando-a
    # ao encontrar um separador. Espaços são preservados exatamente.
    resultado = []
    palavra = []

    def _descarregar():
        if palavra:
            resultado.append("".join(sorted(palavra)))
            palavra.clear()

    for ch in s:
        if ch == " ":
            _descarregar()
            resultado.append(" ")
        else:
            palavra.append(ch)
    _descarregar()

    return "".join(resultado)
