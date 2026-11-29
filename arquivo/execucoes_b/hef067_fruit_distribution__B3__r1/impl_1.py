def fruit_distribution(s, n):
    """
    Dada a string com a quantidade de maçãs e laranjas e o total de frutas
    na cesta, retorna a quantidade de mangas (total - maçãs - laranjas).
    """
    partes = s.split()
    apples = int(partes[0])
    oranges = int(partes[3])
    return n - apples - oranges
