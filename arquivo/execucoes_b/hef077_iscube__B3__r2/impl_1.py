def iscube(a):
    '''
    Retorna True se o inteiro a é o cubo de algum inteiro.
    Considera também valores negativos (ex.: -1 = (-1)**3).
    '''
    if a == 0:
        return True
    n = round(abs(a) ** (1 / 3))
    # Verifica candidatos próximos para evitar erros de ponto flutuante
    for candidate in (n - 1, n, n + 1):
        if candidate ** 3 == abs(a):
            return True
    return False
