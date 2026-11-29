def is_multiply_prime(a):
    # Exemplos resolvidos à mão:
    # a = 30  -> 30 = 2 * 3 * 5 (três primos, produto com repetição permitida) -> True
    # a = 8   -> 8 = 2 * 2 * 2 (três primos com repetição) -> True
    # a = 12  -> 12 = 2 * 2 * 3 (três primos com repetição) -> True
    # a = 7   -> primo, só 1 fator primo -> False
    # a = 6   -> 2 * 3, só 2 fatores -> False
    # a = 60  -> 2 * 2 * 3 * 5, 4 fatores -> False

    if a < 2:
        return False

    count = 0
    n = a
    p = 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            count += 1
            if count > 3:
                return False
        p += 1
    if n > 1:
        count += 1

    return count == 3
