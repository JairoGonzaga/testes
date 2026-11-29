def fruit_distribution(s, n):
    """
    Dada uma string no formato "X apples and Y oranges" e o total de frutas n,
    retorna a quantidade de mangos: n - X - Y.
    """
    parts = s.split()
    apples = int(parts[0])
    oranges = int(parts[3])
    return n - apples - oranges
