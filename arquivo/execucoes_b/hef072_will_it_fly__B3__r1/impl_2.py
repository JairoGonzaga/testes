def will_it_fly(q, w):
    # Estratégia diferente: compara a lista com seu reverso via índices
    # (dois ponteiros convergindo do início e do fim), em vez de q == q[::-1].
    def _is_palindrome(seq):
        i, j = 0, len(seq) - 1
        while i < j:
            if seq[i] != seq[j]:
                return False
            i += 1
            j -= 1
        return True

    # Soma acumulada por redução explícita, em vez de sum().
    def _total(seq):
        acc = 0
        for x in seq:
            acc += x
        return acc

    return _is_palindrome(q) and _total(q) <= w
