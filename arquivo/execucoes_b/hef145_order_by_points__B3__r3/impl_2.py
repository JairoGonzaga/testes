def order_by_points(nums):
    def digit_sum(n):
        # Soma dos dígitos do valor absoluto, tratando o sinal separadamente
        return sum(int(ch) for ch in str(abs(n)))

    # Pares (índice, valor): o índice garante a ordem original em caso de empate
    indexed = list(enumerate(nums))
    # Ordena pela soma dos dígitos e, em seguida, pelo índice original
    indexed.sort(key=lambda pair: (digit_sum(pair[1]), pair[0]))
    return [value for _, value in indexed]
