def total_match(lst1, lst2):
    '''
    Retorna a lista cujo total de caracteres somados em todas as strings
    seja menor que o da outra lista. Em caso de empate, retorna lst1.
    '''
    total1 = sum(len(s) for s in lst1)
    total2 = sum(len(s) for s in lst2)

    if total1 <= total2:
        return lst1
    return lst2
