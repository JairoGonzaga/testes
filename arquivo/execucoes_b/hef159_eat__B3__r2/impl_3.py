def eat(number, need, remaining):
    # Resolução manual dos exemplos:
    # eat(5, 6, 10): come min(6, 10) = 6 -> total 5+6 = 11, sobra 10-6 = 4 -> [11, 4]
    # eat(4, 8, 9):  come min(8, 9) = 8 -> total 4+8 = 12, sobra 9-8 = 1 -> [12, 1]
    # eat(2, 11, 5): come min(11, 5) = 5 -> total 2+5 = 7, sobra 5-5 = 0 -> [7, 0]
    eaten_now = min(need, remaining)
    total = number + eaten_now
    left = remaining - eaten_now
    return [total, left]
