def exchange(lst1, lst2):
    # Estratégia alternativa: contar elementos ímpares em vez de iterar
    # sobre lst1 comparando paridade diretamente. Como as trocas são ilimitadas,
    # basta que a quantidade total de pares disponíveis em lst2 seja suficiente
    # para cobrir todos os ímpares de lst1.
    odd_in_lst1 = sum(1 for x in lst1 if x % 2 != 0)
    even_in_lst2 = sum(1 for y in lst2 if y % 2 == 0)
    return "YES" if even_in_lst2 >= odd_in_lst1 else "NO"
