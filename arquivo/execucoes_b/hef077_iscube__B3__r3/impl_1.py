def iscube(a):
    '''
    Retorna True se o inteiro a for o cubo de algum inteiro.
    Considera valores negativos (ex.: -1 = (-1)**3).
    '''
    if a == 0:
        return True
    n = round(abs(a) ** (1 / 3))
    # Ajuste de possíveis erros de ponto flutuante na raiz cúbica
    for candidate in (n - 1, n, n + 1):
        if candidate ** 3 == abs(a):
            return True
    return False
