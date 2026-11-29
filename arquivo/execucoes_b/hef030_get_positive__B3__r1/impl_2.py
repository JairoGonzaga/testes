def get_positive(l: list):
    # Estratégia alternativa: usar filter com um predicado nomeado,
    # em vez de list comprehension ou laço explícito.
    def _is_strictly_positive(x):
        return x > 0

    return list(filter(_is_strictly_positive, l))
