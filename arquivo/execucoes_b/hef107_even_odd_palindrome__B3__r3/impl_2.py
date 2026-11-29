def even_odd_palindrome(n):
    # Estratégia alternativa: gera os palíndromos diretamente por construção
    # (espelhando a metade inicial), em vez de testar cada inteiro como string.
    # Ao final, conta pares e ímpares dentro de [1, n].

    def _palindromes_up_to(limit):
        found = []
        # Palíndromos de k dígitos são formados espelhando um prefixo.
        for length in range(1, len(str(limit)) + 1):
            half_len = (length + 1) // 2
            start = 10 ** (half_len - 1)
            end = 10 ** half_len
            for prefix in range(start, end):
                s = str(prefix)
                if length % 2 == 0:
                    text = s + s[::-1]
                else:
                    text = s + s[-2::-1]
                value = int(text)
                if 1 <= value <= limit:
                    found.append(value)
        return found

    even_count = 0
    odd_count = 0
    for p in _palindromes_up_to(n):
        if p % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return (even_count, odd_count)
