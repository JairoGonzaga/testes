def is_happy(s):
    # Estratégia alternativa: janela deslizante de tamanho 3 verificada
    # através de conjuntos (set) de cada janela, em vez de comparações diretas.
    if len(s) < 3:
        return False
    for i in range(len(s) - 2):
        window = s[i:i + 3]
        if len(set(window)) != 3:
            return False
    return True
