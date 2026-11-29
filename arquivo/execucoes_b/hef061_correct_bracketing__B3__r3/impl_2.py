def correct_bracketing(brackets: str):
    # Estratégia alternativa: contagem de saldo (depth counter) em vez de pilha.
    # O saldo nunca pode ficar negativo (um ")" sem "(" antes é inválido),
    # e no fim deve ser exatamente zero (todo "(" fechado).
    balance = 0
    for ch in brackets:
        if ch == "(":
            balance += 1
        elif ch == ")":
            balance -= 1
            if balance < 0:
                return False
    return balance == 0
