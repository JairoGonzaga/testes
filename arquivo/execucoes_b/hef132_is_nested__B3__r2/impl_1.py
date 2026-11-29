def is_nested(string):
    '''
    Create a function that takes a string as input which contains only square brackets.
    The function should return True if and only if there is a valid subsequence of brackets
    where at least one bracket in the subsequence is nested.

    is_nested('[[]]') ➞ True
    is_nested('[]]]]]]][[[[[]') ➞ False
    is_nested('[][]') ➞ False
    is_nested('[]') ➞ False
    is_nested('[[][]]') ➞ True
    is_nested('[[]][[') ➞ True
    '''
    stack = []
    # Índices de colchetes de abertura que já foram fechados (formam pares válidos)
    nested_found = False
    # Rastreia, para cada '[' aberto, se existe algum par fechado dentro dele
    inner_closed = []

    for ch in string:
        if ch == '[':
            stack.append(False)
            inner_closed.append(False)
        elif ch == ']':
            if stack:
                stack.pop()
                had_inner = inner_closed.pop()
                if had_inner:
                    # Este par contém um par válido aninhado
                    nested_found = True
                # Marca o pai (se houver) como tendo um par fechado dentro dele
                if inner_closed:
                    inner_closed[-1] = True

    return nested_found
