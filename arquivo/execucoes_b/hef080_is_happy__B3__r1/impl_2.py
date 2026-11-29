def is_happy(s):
    # Estratégia alternativa: verificar janelas de 3 caracteres via conjunto,
    # usando all() sobre os índices, em vez do laço/if direto.
    if len(s) < 3:
        return False
    return all(len({s[i], s[i + 1], s[i + 2]}) == 3 for i in range(len(s) - 2))
