def generate_integers(a, b):
    lo, hi = (a, b) if a <= b else (b, a)
    # Interseção do intervalo [lo, hi] com o conjunto dos dígitos pares {0,2,4,6,8}
    # visto como faixa de inteiros de 0 a 8, filtrando por paridade via máscara de bits.
    EVEN_MASK = 0b0101010101  # bits 0,2,4,6,8 correspondem aos dígitos pares
    return [d for d in range(max(lo, 0), min(hi, 9) + 1) if (EVEN_MASK >> d) & 1]
