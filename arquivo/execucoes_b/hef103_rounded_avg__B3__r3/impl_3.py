def rounded_avg(n, m):
    # Exemplos resolvidos à mão:
    # rounded_avg(1, 5): média de 1..5 = (1+2+3+4+5)/5 = 3.0 -> 3 -> "0b11"
    # rounded_avg(7, 5): n > m -> -1
    # rounded_avg(10, 20): soma = 165, quantidade = 11, média = 15.0 -> 15 -> "0b1111"
    # rounded_avg(20, 33): soma = (20+33)*14/2 = 371, quantidade = 14, média = 26.5 -> arredonda para par: 26 -> "0b11010"

    if n > m:
        return -1

    # soma da progressão aritmética de n até m e quantidade de termos
    count = m - n + 1
    total = (n + m) * count // 2

    # média exata em racional: total / count
    # arredondamento "half to even" (padrão do round do Python), feito com inteiros
    q, r = divmod(2 * total + count, 2 * count)
    # q = floor(média + 0.5); tratar empate (média exatamente x.5) para o par mais próximo
    if 2 * total % (2 * count) == count:
        # empate: média exatamente no meio entre dois inteiros
        avg_int = q if q % 2 == 0 else q - 1
    else:
        avg_int = q

    return bin(avg_int)
