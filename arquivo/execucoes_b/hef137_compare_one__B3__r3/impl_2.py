from decimal import Decimal, InvalidOperation


def _to_decimal(value):
    # Converte o valor para Decimal, tratando "," como separador decimal.
    # Retorna None se não for possível converter (não ocorre nas entradas válidas).
    if isinstance(value, str):
        normalized = value.replace(",", ".")
        return Decimal(normalized)
    return Decimal(str(value))


def compare_one(a, b):
    # Estratégia: compara as representações numéricas (Decimal) e, em seguida,
    # devolve o original (preservando o tipo) escolhendo por índice.
    da = _to_decimal(a)
    db = _to_decimal(b)

    if da == db:
        return None

    # Escolhe o original de maior valor numérico, mantendo seu tipo.
    candidates = (a, b)
    values = (da, db)
    winner_index = 0 if values[0] > values[1] else 1
    return candidates[winner_index]
