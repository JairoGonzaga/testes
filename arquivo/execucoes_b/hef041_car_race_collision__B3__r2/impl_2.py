def car_race_collision(n: int):
    # Cada par (carro indo para a direita, carro indo para a esquerda) colide exatamente uma vez.
    # Contamos os pares por meio de uma soma de contribuições unitárias.
    if n <= 0:
        return 0
    return sum(1 for _left in range(n) for _right in range(n))
