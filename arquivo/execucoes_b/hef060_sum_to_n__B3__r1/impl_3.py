def sum_to_n(n: int):
    # Exemplos resolvidos à mão:
    # sum_to_n(1)  -> 1
    # sum_to_n(5)  -> 1+2+3+4+5 = 15
    # sum_to_n(10) -> 55
    # Fórmula de Gauss: n*(n+1)/2 (inteiro, pois n*(n+1) é sempre par)
    return n * (n + 1) // 2
