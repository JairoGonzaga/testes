def exchange(lst1, lst2):
    # Estratégia alternativa: em vez de contar elementos pares/ímpares de forma
    # direta, basta comparar a quantidade de ímpares em lst1 com a quantidade
    # de pares em lst2. Cada ímpar de lst1 precisa ser trocado por um par de lst2,
    # e como não há limite de trocas, a condição é apenas que haja pares
    # suficientes em lst2 para cobrir todos os ímpares de lst1.
    odd_in_lst1 = sum(1 for x in lst1 if x % 2 != 0)
    even_in_lst2 = len(lst2) - sum(1 for x in lst2 if x % 2 != 0)
    return "YES" if even_in_lst2 >= odd_in_lst1 else "NO"
