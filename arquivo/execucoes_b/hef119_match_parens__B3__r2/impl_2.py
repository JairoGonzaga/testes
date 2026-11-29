def match_parens(lst):
    # Estratégia alternativa: em vez de testar as duas concatenações,
    # verifica-se o saldo mínimo (prefixo) e o saldo total de cada string.
    # Uma string com saldo final s e saldo mínimo m (m <= 0) pode ser
    # colocada no início se m >= 0 (nunca fica negativa sozinha);
    # colocada no fim, exige que o saldo acumulado anterior k satisfaça k + m >= 0.
    # Uma ordem (A, B) é válida se A não fica negativa e o total fecha em zero
    # com B não ficando negativa após A. Basta testar as duas ordens com esses
    # dois números resumidos, sem construir as strings concatenadas.

    def resumo(s):
        saldo = 0
        minimo = 0
        for c in s:
            saldo += 1 if c == '(' else -1
            if saldo < minimo:
                minimo = saldo
        return saldo, minimo

    (s1, m1), (s2, m2) = resumo(lst[0]), resumo(lst[1])

    # Ordem (lst[0], lst[1]): exige m1 >= 0 (equivalente a m1 == 0)
    # e que, após a primeira, s1 + m2 >= 0; e saldo total zero.
    ordem_1 = (m1 >= 0) and (s1 + m2 >= 0) and (s1 + s2 == 0)
    # Ordem (lst[1], lst[0])
    ordem_2 = (m2 >= 0) and (s2 + m1 >= 0) and (s1 + s2 == 0)

    return 'Yes' if (ordem_1 or ordem_2) else 'No'
