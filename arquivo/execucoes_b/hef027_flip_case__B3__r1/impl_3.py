def flip_case(string: str) -> str:
    """ For a given string, flip lowercase characters to uppercase and uppercase to lowercase.
    >>> flip_case('Hello')
    'hELLO'
    """
    # Exemplos resolvidos à mão:
    # 'Hello'  -> H(maiúsc.)->h, e->E, l->L, l->L, o->O   => 'hELLO'
    # 'abc'    -> a->A, b->B, c->C                         => 'ABC'
    # 'AbC1!'  -> A->a, b->B, C->c, 1 e ! ficam iguais     => 'aBc1!'
    # ''       -> string vazia                             => ''
    return string.swapcase()
