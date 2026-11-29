def even_odd_count(num):
    # Estratégia alternativa: processar os dígitos via string, ignorando o sinal
    # (o '-' é descartado pois só contamos caracteres numéricos).
    # Usamos uma tabela de paridade em vez de operador módulo.
    PARITY = {'0': 'e', '1': 'o', '2': 'e', '3': 'o', '4': 'e',
              '5': 'o', '6': 'e', '7': 'o', '8': 'e', '9': 'o'}
    counts = {'e': 0, 'o': 0}
    for ch in str(abs(int(num))):
        counts[PARITY[ch]] += 1
    return (counts['e'], counts['o'])
