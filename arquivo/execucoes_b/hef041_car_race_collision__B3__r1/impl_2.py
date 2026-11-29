def _pares_cruzados(n: int) -> int:
    # Conta pares (carro_esq_dir, carro_dir_esq) somando, para cada carro
    # da esquerda para a direita, a quantidade de carros da outra direção.
    total = 0
    for _ in range(n):
        total += n
    return total


def car_race_collision(n: int):
    """
    Retorna o número de colisões entre n carros indo da esquerda para a direita
    e n carros indo da direita para a esquerda. Cada par (um de cada conjunto)
    colide exatamente uma vez, então o total é n * n.
    """
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n deve ser um inteiro")
    if n < 0:
        raise ValueError("n não pode ser negativo")
    return _pares_cruzados(n)
