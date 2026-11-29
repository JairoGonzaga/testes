def eat(number, need, remaining):
    # Estratégia alternativa: trabalhar com o "déficit" de cenouras e o
    # mínimo entre o que é necessário e o que está disponível.
    # Quantidade realmente comida = min(need, remaining), tratando remaining >= 0.
    eaten_now = min(need, remaining)
    total = number + eaten_now
    left = remaining - eaten_now
    return [total, left]
