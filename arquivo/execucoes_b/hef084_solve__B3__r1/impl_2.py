def solve(N):
    # Estratégia alternativa: soma dos dígitos via divisão recursiva por 10
    # (em vez de converter para string), depois conversão para binário
    # com construção manual dos bits (sem bin()).

    def digit_sum(n):
        # soma os dígitos de n de forma recursiva
        if n < 10:
            return n
        return n % 10 + digit_sum(n // 10)

    def to_binary(n):
        # constrói a representação binária acumulando bits do menos significativo
        if n == 0:
            return "0"
        bits = []
        while n > 0:
            bits.append("1" if n & 1 else "0")
            n >>= 1
        return "".join(reversed(bits))

    return to_binary(digit_sum(N))
