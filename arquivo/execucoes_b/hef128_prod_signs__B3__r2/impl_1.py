def prod_signs(arr):
    """
    Return the sum of magnitudes of integers multiplied by the product of
    all signs of each number in the array (sign values are 1, -1 or 0).
    Return None for an empty array.
    """
    if not arr:
        return None

    magnitude_sum = sum(abs(x) for x in arr)

    sign_product = 1
    for x in arr:
        if x > 0:
            sign = 1
        elif x < 0:
            sign = -1
        else:
            sign = 0
        sign_product *= sign

    return magnitude_sum * sign_product
