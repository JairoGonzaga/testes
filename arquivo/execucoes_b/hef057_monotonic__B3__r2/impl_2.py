def monotonic(l: list):
    # Estratégia alternativa: classificar cada par adjacente pelo sinal da diferença
    # e verificar se todos os sinais não-nulos são iguais.
    # Listas com 0 ou 1 elemento são vacuamente monotônicas (retorna True).
    def _sinal(a, b):
        if b > a:
            return 1
        if b < a:
            return -1
        return 0

    sinais = {_sinal(a, b) for a, b in zip(l, l[1:])}
    sinais.discard(0)
    return len(sinais) <= 1
