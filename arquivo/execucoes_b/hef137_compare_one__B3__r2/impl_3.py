def compare_one(a, b):
    """
    Create a function that takes integers, floats, or strings representing
    real numbers, and returns the larger variable in its given variable type.
    Return None if the values are equal.
    Note: If a real number is represented as a string, the floating point might be . or ,
    """
    def _to_float(x):
        if isinstance(x, str):
            return float(x.replace(",", "."))
        return float(x)

    va = _to_float(a)
    vb = _to_float(b)

    if va == vb:
        return None
    return a if va > vb else b
