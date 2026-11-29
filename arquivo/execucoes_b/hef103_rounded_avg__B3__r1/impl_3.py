def rounded_avg(n, m):
    # Exemplos resolvidos à mão:
    # rounded_avg(1, 5): média de 1..5 = (1+2+3+4+5)/5 = 3.0 -> 3 -> bin = "0b11"
    # rounded_avg(7, 5): n > m -> -1
    # rounded_avg(10, 20): soma = 165, quantidade = 11, média = 15.0 -> 15 -> bin = "0b1111"
    # rounded_avg(20, 33): soma = (20+33)*14/2 = 371, quantidade = 14, média = 26.5 -> arredonda para 26 (half-even) -> bin = "0b11010"

    if n > m:
        return -1

    total = (n + m) * (m - n + 1) // 2
    count = m - n + 1
    # Arredondamento inteiro: round-half-to-even, igual ao round() do Python
    avg = round(total / count)
    return bin(avg)
