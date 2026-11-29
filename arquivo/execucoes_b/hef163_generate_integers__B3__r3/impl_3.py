def generate_integers(a, b):
    # Exemplos resolvidos à mão:
    # 1) a=2, b=8: intervalo [2..8] -> pares: 2,4,6,8 -> [2, 4, 6, 8]
    # 2) a=8, b=2: ordena limites -> [2..8] -> [2, 4, 6, 8]
    # 3) a=10, b=14: intervalo [10..14] -> dígitos pares de 10..14 são
    #    apenas os dígitos 0,2,4,6,8 presentes nesse intervalo; como o
    #    intervalo só contém números de 2 dígitos maiores que 9, nenhum
    #    dígito de 1 algarismo cai no intervalo -> []
    #
    # Interpretação: "dígitos pares" são os algarismos (0 a 9) pares que
    # ocorrem como números de um algarismo dentro do intervalo [min, max].

    lo, hi = (a, b) if a <= b else (b, a)
    result = []
    for d in (2, 4, 6, 8):
        if lo <= d <= hi:
            result.append(d)
    return result
