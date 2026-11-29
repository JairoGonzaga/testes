def prod_signs(arr):
    # Estratégia alternativa: separar magnitudes e sinais em uma única passada,
    # acumulando o produto dos sinais como paridade de negativos e a presença de zero.
    if not arr:
        return None

    magnitude_sum = 0
    negatives = 0
    has_zero = False

    for x in arr:
        if x == 0:
            has_zero = True
        elif x < 0:
            negatives += 1
        magnitude_sum += abs(x)

    if has_zero:
        return 0

    sign = -1 if negatives % 2 == 1 else 1
    return sign * magnitude_sum
