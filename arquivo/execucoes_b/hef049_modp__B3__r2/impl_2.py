def modp(n: int, p: int):
    # Exponenciação por quadrados (square-and-multiply), processando os bits de n
    # do mais significativo para o menos significativo, sem usar pow() embutido.
    # Mantém todos os valores reduzidos módulo p para evitar crescimento numérico.
    result = 1 % p
    for bit in bin(n)[2:]:
        result = (result * result) % p
        if bit == "1":
            result = (result * 2) % p
    return result
