def prime_fib(n: int):
    # Estratégia alternativa: gerar Fibonacci incrementalmente e filtrar primos
    # com um crivo de primalidade por divisão até a raiz quadrada, contando
    # os termos que são simultaneamente Fibonacci e primos.

    def is_prime(m: int) -> bool:
        if m < 2:
            return False
        if m < 4:
            return True
        if m % 2 == 0:
            return False
        d = 3
        while d * d <= m:
            if m % d == 0:
                return False
            d += 2
        return True

    count = 0
    a, b = 0, 1  # F(0), F(1)
    while True:
        a, b = b, a + b  # avança para F(k+1)
        # Após a atualização, 'a' é F(k) para k >= 1, sem repetir o termo 1 da sequência.
        if is_prime(a):
            count += 1
            if count == n:
                return a
