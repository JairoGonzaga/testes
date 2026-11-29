from decimal import Decimal


def _to_decimal(value):
    # Normaliza o valor para Decimal: aceita int, float e str (com '.' ou ',' como separador decimal).
    if isinstance(value, bool):
        raise TypeError("booleans não são números reais válidos")
    if isinstance(value, (int, float)):
        return Decimal(str(value))
    if isinstance(value, str):
        return Decimal(value.replace(",", "."))
    raise TypeError("tipo não suportado")


def compare_one(a, b):
    da = _to_decimal(a)
    db = _to_decimal(b)
    if da == db:
        return None
    return a if da > db else b
