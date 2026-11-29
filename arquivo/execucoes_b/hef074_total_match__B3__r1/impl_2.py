def total_match(lst1, lst2):
    def char_count(strings):
        return sum(map(len, strings))

    # Compara o total de caracteres de cada lista; em caso de empate, mantém a primeira.
    return lst2 if char_count(lst2) < char_count(lst1) else lst1
