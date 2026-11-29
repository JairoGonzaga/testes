def compare_one(a, b):
    def to_number(value):
        if isinstance(value, str):
            return float(value.replace(",", "."))
        return value

    if to_number(a) == to_number(b):
        return None
    return a if to_number(a) > to_number(b) else b
