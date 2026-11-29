def correct_bracketing(brackets: str):
    # Estratégia alternativa: contagem de saldo (balance) em vez de pilha.
    # Percorre a string mantendo um saldo: "<" incrementa, ">" decrementa.
    # Se o saldo ficar negativo em algum ponto, há um ">" sem abertura correspondente.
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
