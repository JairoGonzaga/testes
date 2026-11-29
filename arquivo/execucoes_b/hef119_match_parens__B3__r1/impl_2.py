def match_parens(lst):
    # Estratégia alternativa: em vez de testar as duas concatenações
    # diretamente, calculamos para cada string o saldo final e o menor
    # prefixo (saldo mínimo). Uma string pode "entrar" primeiro se seu
    # mínimo não deixa o saldo negativo, dado o saldo acumulado antes dela.

    def stats(s):
        bal = 0
        mn = 0
        for ch in s:
            bal += 1 if ch == '(' else -1
            if bal < mn:
                mn = bal
        return bal, mn

    a, b = lst[0], lst[1]
    total_a, min_a = stats(a)
    total_b, min_b = stats(b)

    # Ordem a + b: a precisa ser válida sozinha no prefixo (min_a >= 0),
    # e depois b deve ter saldo inicial total_a, sem ficar negativo.
    if min_a >= 0 and total_a + min_b >= 0 and total_a + total_b == 0:
        return 'Yes'
    # Ordem b + a: análogo.
    if min_b >= 0 and total_b + min_a >= 0 and total_a + total_b == 0:
        return 'Yes'
    return 'No'
