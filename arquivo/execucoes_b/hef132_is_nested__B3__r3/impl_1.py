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
    # Índices dos colchetes de abertura que já estão "aninhados" dentro
    # de um par válido (um '[' fechado enquanto há outro '[' aberto abaixo dele).
    nested = False
    for ch in string:
        if ch == '[':
            stack.append(ch)
        elif ch == ']':
            if stack:
                stack.pop()
                # Após fechar um par, se ainda há um '[' aberto, o par atual
                # está aninhado dentro dele.
                if stack:
                    nested = True
    return nested
