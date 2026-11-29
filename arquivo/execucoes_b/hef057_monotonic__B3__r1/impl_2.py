def monotonic(l: list):
    # Estratégia alternativa: contar pares adjacentes com sinal de comparação.
    # Lista monotônica  <=>  o conjunto de sinais das diferenças adjacentes
    # não contém simultaneamente +1 (subida) e -1 (descida).
    def sinal(a, b):
        if a < b:
            return 1
        if a > b:
            return -1
        return 0

    sinais = {sinal(l[i], l[i + 1]) for i in range(len(l) - 1)}
    sinais.discard(0)
    return not (1 in sinais and -1 in sinais)
