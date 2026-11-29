def unique_digits(x):
    """Given a list of positive integers x. return a sorted list of all
    elements that hasn't any even digit.

    Note: Returned list should be sorted in increasing order.

    For example:
    >>> unique_digits([15, 33, 1422, 1])
    [1, 15, 33]
    >>> unique_digits([152, 323, 1422, 10])
    []
    """
    # Exemplo 1 (à mão): [15, 33, 1422, 1]
    #   15 -> dígitos 1,5 (sem par) -> mantém
    #   33 -> dígitos 3,3 (sem par) -> mantém
    #   1422 -> contém 4 e 2 -> descarta
    #   1 -> dígito 1 -> mantém
    #   resultado ordenado: [1, 15, 33]
    #
    # Exemplo 2 (à mão): [152, 323, 1422, 10]
    #   152 -> contém 2 -> descarta
    #   323 -> contém 2 -> descarta
    #   1422 -> contém 4 e 2 -> descarta
    #   10 -> contém 0 -> descarta
    #   resultado: []
    #
    # Exemplo 3 (à mão): [] -> []

    def has_even_digit(n):
        return any(int(d) % 2 == 0 for d in str(n))

    return sorted(n for n in x if not has_even_digit(n))
