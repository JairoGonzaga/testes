# Exemplos resolvidos à mão, conforme as regras:
# digits(1)   -> dígitos ímpares: [1]        -> produto 1
# digits(4)   -> dígitos ímpares: []         -> todos pares -> 0
# digits(235) -> dígitos ímpares: [3, 5]     -> produto 15

def digits(n):
    """Given a positive integer n, return the product of the odd digits.
    Return 0 if all digits are even.
    For example:
    digits(1)  == 1
    digits(4)  == 0
    digits(235) == 15
    """
    odd_digits = [int(d) for d in str(abs(n)) if int(d) % 2 == 1]
    if not odd_digits:
        return 0
    product = 1
    for d in odd_digits:
        product *= d
    return product
