def exchange(lst1, lst2):
    # Estratégia alternativa: contar paridades em vez de simular trocas.
    # Basta que a quantidade de ímpares em lst1 seja coberta pela quantidade
    # de pares disponíveis em lst2, pois cada ímpar de lst1 pode ser trocado
    # por um par de lst2 (não há limite de trocas).
    odds_in_lst1 = sum(1 for x in lst1 if x % 2 != 0)
    evens_in_lst2 = sum(1 for x in lst2 if x % 2 == 0)
    return "YES" if evens_in_lst2 >= odds_in_lst1 else "NO"
