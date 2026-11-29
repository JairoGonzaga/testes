def largest_prime_factor(n: int):
    # Estratégia diferente do trial division clássico crescente:
    # remove fatores 2 primeiro e depois varre ímpares a partir de 3 de forma
    # decrescente, usando a raiz quadrada como limite, e acompanha o maior primo
    # encontrado durante a fatoração completa.
    largest = None
    m = n
    while m % 2 == 0:
        largest = 2
        m //= 2

    # Fatoração por varredura de divisores ímpares crescentes até sqrt(m)
    f = 3
    while f * f <= m:
        while m % f == 0:
            largest = f
            m //= f
        f += 2

    # Se sobrou um resto > 1, ele é primo e é o maior fator
    if m > 1:
        largest = m

    return largest
