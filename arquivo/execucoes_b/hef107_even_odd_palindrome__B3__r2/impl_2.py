def even_odd_palindrome(n):
    # Estratégia alternativa: gerar palíndromos diretamente por construção
    # (espelhando a metade) em vez de testar cada número com conversão para string.
    # Usa contagem por dígitos: para cada comprimento L, o palíndromo é definido
    # pela sua metade "prefixo"; o resultado é avaliado pela paridade do último dígito.

    def palindromes_upto(limit):
        result = []
        length = 1
        while True:
            half_len = (length + 1) // 2
            start = 10 ** (half_len - 1)
            end = 10 ** half_len
            found_any = False
            for prefix in range(start, end):
                s = str(prefix)
                if length % 2 == 0:
                    pal = int(s + s[::-1])
                else:
                    pal = int(s + s[-2::-1])
                if pal > limit:
                    break
                result.append(pal)
                found_any = True
            if not found_any or 10 ** (length - 1) > limit:
                break
            length += 1
        return result

    even_count = 0
    odd_count = 0
    for p in palindromes_upto(n):
        if p % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return (even_count, odd_count)
