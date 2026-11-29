def exchange(lst1, lst2):
    """Retorna "YES" se é possível trocar elementos entre lst1 e lst2 de modo
    que todos os elementos de lst1 sejam pares; caso contrário, retorna "NO".
    """
    odd_in_lst1 = sum(1 for x in lst1 if x % 2 != 0)
    even_in_lst2 = sum(1 for x in lst2 if x % 2 == 0)
    return "YES" if even_in_lst2 >= odd_in_lst1 else "NO"
