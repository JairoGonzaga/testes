def sort_array(array):
    # Estratégia alternativa: ordenação por chave composta em vez de sorted() com reverse.
    # Copia a entrada para não alterar o original.
    copia = list(array)
    if not copia:
        return []
    soma_extremos = copia[0] + copia[-1]
    # Se a soma é ímpar -> crescente; se par -> decrescente.
    # Usa-se uma chave que inverte o sentido quando necessário.
    sentido = 1 if soma_extremos % 2 == 1 else -1
    return sorted(copia, key=lambda x: sentido * x)
