import re


def fruit_distribution(s, n):
    # Estratégia alternativa: extrai todos os inteiros da string com regex
    # e os soma, em vez de dividir a string por espaços.
    # A string tem a forma "<a> apples and <o> oranges"; os dois únicos
    # inteiros presentes são a quantidade de maçãs e de laranjas.
    numeros = re.findall(r"\d+", s)
    total_frutas_conhecidas = sum(int(x) for x in numeros)
    return n - total_frutas_conhecidas
