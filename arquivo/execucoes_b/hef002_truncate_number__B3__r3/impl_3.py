def truncate_number(number: float) -> float:
    """ Given a positive floating point number, it can be decomposed into
    and integer part (largest integer smaller than given number) and decimals
    (leftover part always smaller than 1).

    Return the decimal part of the number.
    >>> truncate_number(3.5)
    0.5
    """
    # Exemplos resolvidos à mão:
    # truncate_number(3.5)  -> parte inteira = 3, decimal = 3.5 - 3 = 0.5
    # truncate_number(7.25) -> parte inteira = 7, decimal = 7.25 - 7 = 0.25
    # truncate_number(10.0) -> parte inteira = 10, decimal = 10.0 - 10 = 0.0
    integer_part = int(number)  # para números positivos, int() trunca para baixo
    return number - integer_part
