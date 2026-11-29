def car_race_collision(n: int):
    # Estratégia alternativa: cada carro que vai da esquerda para a direita
    # colide exatamente com todos os n carros que vão da direita para a esquerda.
    # Logo, o total de colisões é o produto n * n (pares ordenados de carros
    # de sentidos opostos), calculado aqui como soma de n termos iguais a n.
    return sum(n for _ in range(n))
