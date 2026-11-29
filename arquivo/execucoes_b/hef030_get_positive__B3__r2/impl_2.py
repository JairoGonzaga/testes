def get_positive(l: list):
    # Estratégia alternativa: filtrar por ordenação de sinal via função auxiliar
    # e usar uma compreensão aplicada sobre a sequência de índices.
    def _is_positive(x) -> bool:
        return x > 0

    return list(filter(_is_positive, l))
