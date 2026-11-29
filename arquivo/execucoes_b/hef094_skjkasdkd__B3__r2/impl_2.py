def skjkasdkd(lst):
    # Estratégia alternativa: crivo de Eratóstenes sobre o intervalo máximo,
    # em vez de testar primalidade elemento a elemento por divisão.
    def _primos_ate(limite):
        if limite < 2:
            return []
        marcados = bytearray([1]) * (limite + 1)
        marcados[0] = 0
        marcados[1] = 0
        i = 2
        while i * i <= limite:
            if marcados[i]:
                marcados[i * i::i] = bytearray(len(marcados[i * i::i]))
            i += 1
        return [n for n in range(limite + 1) if marcados[n]]

    candidatos = [x for x in lst if isinstance(x, int) and x >= 2]
    if not candidatos:
        return 0

    maior = max(candidatos)
    primos = set(_primos_ate(maior))
    maior_primo = None
    for x in candidatos:
        if x in primos and (maior_primo is None or x > maior_primo):
            maior_primo = x

    if maior_primo is None:
        return 0

    return sum(int(d) for d in str(maior_primo))
