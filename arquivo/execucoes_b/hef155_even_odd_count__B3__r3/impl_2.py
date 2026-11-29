def even_odd_count(num):
    """Given an integer. return a tuple that has the number of even and odd digits respectively.

     Example:
        even_odd_count(-12) ==> (1, 1)
        even_odd_count(123) ==> (1, 2)
    """
    # Abordagem alternativa: contagem por fatiamento de string de dígitos
    # usando um dicionário de paridade em vez de conversão int por dígito.
    paridade = {"0": "par", "2": "par", "4": "par", "6": "par", "8": "par"}
    digitos = str(abs(int(num)))
    pares = 0
    impares = 0
    for d in digitos:
        if d in paridade:
            pares += 1
        else:
            impares += 1
    return (pares, impares)
