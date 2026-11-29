def prod_signs(arr):
    """
    Return the sum of magnitudes of integers multiplied by the product of
    all signs of each number in the array (1, -1 or 0).
    Return None for an empty array.
    """
    if not arr:
        return None

    sign_product = 1
    magnitude_sum = 0
    for n in arr:
        if n > 0:
            sign = 1
        elif n < 0:
            sign = -1
        else:
            sign = 0
        sign_product *= sign
        magnitude_sum += abs(n)

    return magnitude_sum * sign_product
