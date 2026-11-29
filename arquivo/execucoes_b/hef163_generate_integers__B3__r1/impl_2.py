def generate_integers(a, b):
    lo, hi = (a, b) if a <= b else (b, a)
    # Interseção do intervalo [lo, hi] com os dígitos pares {0, 2, 4, 6, 8}
    # Os dígitos válidos no resultado são apenas 2, 4, 6, 8 (pares de 1 a 9),
    # conforme os exemplos da especificação.
    candidates = (2, 4, 6, 8)
    return [d for d in candidates if lo <= d <= hi]
