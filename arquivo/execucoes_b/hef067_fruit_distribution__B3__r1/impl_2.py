import re


def fruit_distribution(s, n):
    # Estratégia alternativa: extrair todos os inteiros da string via regex
    # e somá-los, em vez de fazer split por espaços e indexar posições.
    # Assume que a string contém exatamente dois números: maçãs e laranjas.
    numeros = [int(x) for x in re.findall(r"\d+", s)]
    total_frutas_conhecidas = sum(numeros)
    return n - total_frutas_conhecidas
