def change_base(x: int, base: int):
    if x == 0:
        return '0'
    digits = []
    n = x
    while n > 0:
        digits.append(str(n % base))
        n //= base
    return ''.join(reversed(digits))
