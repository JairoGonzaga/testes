def order_by_points(nums):
    def digit_sum(n):
        return sum(int(d) for d in str(abs(n)))

    # sorted() é estável: itens com a mesma soma de dígitos mantêm a ordem original
    return sorted(nums, key=digit_sum)
