def match_parens(lst):
    # Estratégia alternativa: em vez de testar as duas concatenações
    # diretamente, calculamos para cada string o "saldo" (total de '(' menos ')')
    # e o menor saldo atingido ao percorrê-la (pior prefixo).
    # Uma string é "encaixável" à esquerda se o menor saldo não for negativo
    # quando ela vem primeiro com saldo inicial 0; e, de forma análoga,
    # a ordem (a, b) é boa se a não rompe o equilíbrio e, após a, o saldo
    # acumulado (saldo de a) mais o pior prefixo de b não fica negativo.

    def stats(s):
        bal = 0
        low = 0
        for ch in s:
            if ch == '(':
                bal += 1
            else:
                bal -= 1
            if bal < low:
                low = bal
        return bal, low  # (saldo final, menor saldo de prefixo)

    a, b = lst[0], lst[1]
    total_a, min_a = stats(a)
    total_b, min_b = stats(b)

    # Ordem (a, b): precisa que min_a >= 0 e que total_a + min_b >= 0
    # e saldo total zero.
    ordem_ab = (min_a >= 0) and (total_a + min_b >= 0)
    # Ordem (b, a): análogo.
    ordem_ba = (min_b >= 0) and (total_b + min_a >= 0)

    if (total_a + total_b == 0) and (ordem_ab or ordem_ba):
        return 'Yes'
    return 'No'
