def correct_bracketing(brackets: str):
    # Estratégia alternativa: contagem de saldo (depth counter) em vez de pilha.
    # Percorre a string acumulando um saldo: "<" incrementa, ">" decrementa.
    # Se o saldo ficar negativo em algum ponto, um ">" surgiu sem par anterior.
    # Ao final, o saldo deve ser zero para que todo "<" tenha seu ">".
    balance = 0
    for ch in brackets:
        if ch == "<":
            balance += 1
        elif ch == ">":
            balance -= 1
            if balance < 0:
                return False
    return balance == 0
