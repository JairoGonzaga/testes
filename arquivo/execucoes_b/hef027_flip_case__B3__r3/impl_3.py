def flip_case(string: str) -> str:
    """ For a given string, flip lowercase characters to uppercase and uppercase to lowercase.
    >>> flip_case('Hello')
    'hELLO'
    """
    # Exemplos resolvidos à mão:
    # 'Hello' -> H(maiúsculo->minúsculo)=h, e(minúsculo->maiúsculo)=E, l->L, l->L, o->O => 'hELLO'
    # 'abc'   -> 'ABC'
    # 'AbC1!' -> 'aBc1!' (dígitos e símbolos permanecem inalterados)
    # ''      -> ''
    return string.swapcase()
