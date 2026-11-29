def string_sequence(n: int) -> str:
    """ Return a string containing space-delimited numbers starting from 0 upto n inclusive.
    >>> string_sequence(0)
    '0'
    >>> string_sequence(5)
    '0 1 2 3 4 5'
    """
    # Exemplos resolvidos à mão:
    # n = 0  -> números 0..0  -> ["0"]            -> "0"
    # n = 3  -> números 0..3  -> ["0","1","2","3"] -> "0 1 2 3"
    # n = 5  -> números 0..5  -> "0 1 2 3 4 5"
    return " ".join(str(i) for i in range(n + 1))
