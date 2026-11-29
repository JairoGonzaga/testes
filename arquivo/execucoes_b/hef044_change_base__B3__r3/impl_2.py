def change_base(x: int, base: int):
    # Estratégia alternativa: decomposição recursiva por divisão inteira,
    # em vez do laço iterativo com acumulação de restos.
    digits = "0123456789"

    def _encode(n: int) -> str:
        if n < base:
            return digits[n]
        return _encode(n // base) + digits[n % base]

    if x == 0:
        return "0"
    return _encode(x)
