def greatest_common_divisor(a: int, b: int) -> int:
    """ Return a greatest common divisor of two integers a and b
    >>> greatest_common_divisor(3, 5)
    1
    >>> greatest_common_divisor(25, 15)
    5
    """
    # Exemplos resolvidos à mão (algoritmo de Euclides: gcd(a, b) = gcd(b, a mod b)):
    # gcd(3, 5): 5 mod 3 = 2 -> gcd(3, 2): 2 mod 1... -> gcd(2, 1): 1 mod 2 = 1 -> gcd(1, 0) = 1
    # gcd(25, 15): 25 mod 15 = 10 -> gcd(15, 10): 15 mod 10 = 5 -> gcd(10, 5): 10 mod 5 = 0 -> gcd(5, 0) = 5
    # gcd(12, 0): gcd(0, 12) -> 0 mod 12 = 0 -> gcd(12, 0) = 12
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a
