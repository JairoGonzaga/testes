def is_happy(s):
    # Estratégia alternativa: verificar janelas de 3 caracteres deslizantes
    # usando conjuntos, em vez de comparar índices diretamente.
    if len(s) < 3:
        return False
    windows = (s[i:i + 3] for i in range(len(s) - 2))
    return all(len(set(w)) == 3 for w in windows)
