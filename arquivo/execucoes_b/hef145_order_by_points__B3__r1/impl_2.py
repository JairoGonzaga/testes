def order_by_points(nums):
    # Estratégia alternativa: pares (chave, índice) gerados e ordenados via
    # sorted sobre índices, usando a soma dos dígitos do valor absoluto.
    def digit_sum(n):
        return sum(int(d) for d in str(abs(n)))

    indexed = list(enumerate(nums))
    indexed.sort(key=lambda pair: (digit_sum(pair[1]), pair[0]))
    return [value for _, value in indexed]
