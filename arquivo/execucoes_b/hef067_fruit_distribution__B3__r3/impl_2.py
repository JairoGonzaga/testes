import re


def fruit_distribution(s, n):
    # Estratégia alternativa: extrai os inteiros do texto via expressão regular
    # e subtrai a soma deles do total, em vez de fazer split/parse manual.
    numeros = [int(tok) for tok in re.findall(r"\d+", s)]
    return n - sum(numeros)
