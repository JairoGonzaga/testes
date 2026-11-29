def digits(n):
    # Exemplos resolvidos à mão:
    # digits(1): dígitos ímpares = [1] -> produto = 1
    # digits(4): dígitos = [4], nenhum ímpar -> retorna 0
    # digits(235): dígitos ímpares = [3, 5] -> 3 * 5 = 15
    product = 1
    found_odd = False
    for ch in str(abs(n)):
        d = int(ch)
        if d % 2 == 1:
            product *= d
            found_odd = True
    return product if found_odd else 0
