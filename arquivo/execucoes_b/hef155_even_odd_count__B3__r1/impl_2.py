def even_odd_count(num):
    # Estratégia alternativa: processa a string dos dígitos com um mapa de
    # paridade em vez de aritmética com módulo/divisão.
    # O sinal '-' é ignorado, pois não é dígito.
    parity = {"0": 0, "2": 0, "4": 0, "6": 0, "8": 0,
              "1": 1, "3": 1, "5": 1, "7": 1, "9": 1}
    digits = str(abs(num))
    counts = [0, 0]
    for ch in digits:
        counts[parity[ch]] += 1
    return (counts[0], counts[1])
