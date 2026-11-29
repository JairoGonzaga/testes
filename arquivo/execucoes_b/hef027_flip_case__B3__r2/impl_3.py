def flip_case(string: str) -> str:
    """ For a given string, flip lowercase characters to uppercase and uppercase to lowercase.
    >>> flip_case('Hello')
    'hELLO'
    """
    # Exemplos resolvidos à mão:
    # 'Hello'  -> H(maiúsc.)->h, e->E, l->L, l->L, o->O  => 'hELLO'
    # 'abc'    -> a->A, b->B, c->C                        => 'ABC'
    # 'XyZ1!'  -> X->x, y->Y, Z->z, 1 e ! ficam iguais    => 'xYz1!'
    return string.swapcase()
