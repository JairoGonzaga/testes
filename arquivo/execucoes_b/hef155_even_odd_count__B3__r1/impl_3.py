def even_odd_count(num):
    """Given an integer. return a tuple that has the number of even and odd digits respectively.

     Example:
        even_odd_count(-12) ==> (1, 1)
        even_odd_count(123) ==> (1, 2)
    """
    # Exemplos resolvidos à mão:
    # 1) num = -12 -> ignora o sinal -> dígitos "1", "2"
    #    "1" é ímpar, "2" é par -> (par, ímpar) = (1, 1)
    # 2) num = 123 -> dígitos "1", "2", "3"
    #    "1" ímpar, "2" par, "3" ímpar -> (1, 2)
    # 3) num = 0 -> dígito "0" -> par -> (1, 0)

    even = 0
    odd = 0
    for ch in str(abs(num)):
        if int(ch) % 2 == 0:
            even += 1
        else:
            odd += 1
    return (even, odd)
