from decimal import Decimal, InvalidOperation


def _to_decimal(value):
    # Converte o valor para Decimal, normalizando vírgula decimal para ponto.
    if isinstance(value, str):
        return Decimal(value.replace(",", "."))
    return Decimal(str(value))


def compare_one(a, b):
    # Estratégia alternativa: compara por Decimal (valor numérico) e, se
    # iguais, retorna None; caso contrário devolve o original maior,
    # preservando o tipo (int, float ou str).
    try:
        da = _to_decimal(a)
        db = _to_decimal(b)
    except (InvalidOperation, ValueError):
        raise ValueError("valor não representa número real")

    if da == db:
        return None
    return a if da > db else b
