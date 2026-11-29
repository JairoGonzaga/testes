def even_odd_palindrome(n):
    # Estratégia alternativa: pré-computa a contagem de palíndromos por prefixo
    # usando uma varredura em "fatias" de palíndromos construídos a partir da metade,
    # em vez de testar cada inteiro individualmente como string.

    def _build_palindromes(limit):
        # Gera todos os palíndromos decimais positivos <= limit construindo-os
        # a partir de uma metade (prefixo) e espelhando-a.
        result = []
        length = 1
        while True:
            half_len = (length + 1) // 2
            start = 10 ** (half_len - 1)
            end = 10 ** half_len
            produced_any = False
            for half in range(start, end):
                s = str(half)
                if length % 2 == 0:
                    p_str = s + s[::-1]
                else:
                    p_str = s + s[-2::-1]
                p = int(p_str)
                if p > limit:
                    # Como o prefixo cresce monotonicamente, palíndromos desse
                    # tamanho seguintes também excederiam o limite.
                    if produced_any or p > limit:
                        break
                produced_any = True
                if p <= limit:
                    result.append(p)
            if 10 ** (half_len - 1) * (10 if length % 2 else 1) > limit * 10:
                break
            if int(('9' * length)) > limit and length > len(str(limit)):
                break
            length += 1
        return result

    if n < 1:
        return (0, 0)

    palindromes = _build_palindromes(n)
    # Garante unicidade e ordenação (cada palíndromo surge uma vez por tamanho).
    palindromes = sorted(set(p for p in palindromes if 1 <= p <= n))

    even_count = 0
    odd_count = 0
    for p in palindromes:
        if p % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

    return (even_count, odd_count)
