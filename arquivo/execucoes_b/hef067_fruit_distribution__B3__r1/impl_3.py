def fruit_distribution(s, n):
    # Exemplos resolvidos à mão:
    # "5 apples and 6 oranges", 19 -> 19 - 5 - 6 = 8
    # "0 apples and 1 oranges", 3  -> 3 - 0 - 1 = 2
    # "100 apples and 1 oranges", 120 -> 120 - 100 - 1 = 19
    #
    # Estratégia: extrair os inteiros da string (maçãs e laranjas, nessa ordem)
    # e subtrair de n o total de maçãs e laranjas.
    partes = s.split()
    numeros = [int(p) for p in partes if p.isdigit()]
    maçãs, laranjas = numeros[0], numeros[1]
    return n - maçãs - laranjas
