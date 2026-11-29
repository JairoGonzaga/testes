def correct_bracketing(brackets: str):
    """ brackets is a string of "<" and ">".
    return True if every opening bracket has a corresponding closing bracket.

    >>> correct_bracketing("<")
    False
    >>> correct_bracketing("<>")
    True
    >>> correct_bracketing("<<><>>")
    True
    >>> correct_bracketing("><<>")
    False
    """
    # Estratégia alternativa: contagem de saldo (balanço) em vez de pilha.
    # O saldo representa quantos "<" estão abertos no momento.
    # Se o saldo ficar negativo, há um ">" sem abertura correspondente.
    # Ao final, o saldo deve ser zero para que todos os "<" sejam fechados.
    balance = 0
    for ch in brackets:
        if ch == "<":
            balance += 1
        elif ch == ">":
            balance -= 1
            if balance < 0:
                return False
    return balance == 0
