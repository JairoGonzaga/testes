def car_race_collision(n: int):
    """
    Imagine a road that's a perfectly straight infinitely long line.
    n cars are driving left to right;  simultaneously, a different set of n cars
    are driving right to left.   The two sets of cars start out being very far from
    each other.  All cars move in the same speed.  Two cars are said to collide
    when a car that's moving left to right hits a car that's moving right to left.
    However, the cars are infinitely sturdy and strong; as a result, they continue moving
    in their trajectory as if they did not collide.

    This function outputs the number of such collisions.
    """
    # Exemplos resolvidos à mão:
    # n = 0 -> nenhum carro em cada sentido -> 0 colisões
    # n = 1 -> 1 carro L->R e 1 carro R->L -> 1 colisão
    # n = 2 -> cada carro L->R colide com cada carro R->L -> 2 * 2 = 4 colisões
    # n = 3 -> 3 * 3 = 9 colisões
    # Como cada par (esquerda->direita, direita->esquerda) colide exatamente uma vez
    # e os carros não param, o total é n * n.
    return n * n
