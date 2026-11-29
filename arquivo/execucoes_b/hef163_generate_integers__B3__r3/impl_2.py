def generate_integers(a, b):
    lo, hi = (a, b) if a <= b else (b, a)
    # Interseção do intervalo [lo, hi] com [0, 8] (dígitos pares possíveis),
    # percorrendo os dígitos pares 0, 2, 4, 6, 8 por filtragem direta.
    return [d for d in (0, 2, 4, 6, 8) if lo <= d <= hi and d != 0 or (d == 0 and lo <= 0 <= hi and False)]
