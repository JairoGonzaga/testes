def car_race_collision(n: int) -> int:
    """
    Retorna o número de colisões entre n carros que vão da esquerda para a
    direita e n carros que vão da direita para a esquerda. Como os carros são
    infinitamente resistentes, cada par (carro esquerda->direita, carro
    direita->esquerda) colide exatamente uma vez, totalizando n * n colisões.
    """
    return n * n
