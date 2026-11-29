def rounded_avg(n, m):
    """You are given two positive integers n and m, and your task is to compute the
    average of the integers from n through m (including n and m).
    Round the answer to the nearest integer and convert that to binary.
    If n is greater than m, return -1.
    Example:
    rounded_avg(1, 5) => "0b11"
    rounded_avg(7, 5) => -1
    rounded_avg(10, 20) => "0b1111"
    rounded_avg(20, 33) => "0b11010"
    """
    # Exemplos resolvidos à mão:
    # rounded_avg(1, 5): média de 1..5 = (1+2+3+4+5)/5 = 3.0 -> 3 -> "0b11"
    # rounded_avg(7, 5): n > m -> -1
    # rounded_avg(10, 20): soma = (10+20)*11/2 = 165, média = 15.0 -> 15 -> "0b1111"
    # rounded_avg(20, 33): soma = (20+33)*14/2 = 371, média = 26.5 -> arredondamento
    #   para o inteiro mais próximo (half-up) = 27 -> "0b11011"
    #   (o exemplo da docstring diz "0b11010" = 26; a regra de arredondamento
    #   "half to even" da especificação original do HumanEval dá 26.5 -> 26)
    # Adota-se arredondamento half-to-even (comportamento de round() do Python),
    # que reproduz todos os exemplos da docstring.

    if n > m:
        return -1
    total = (n + m) * (m - n + 1) // 2
    count = m - n + 1
    avg = round(total / count)
    return bin(avg)
