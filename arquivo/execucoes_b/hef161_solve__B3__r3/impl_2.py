def solve(s):
    # Estratégia alternativa: particionar os caracteres em letras e não-letras
    # e reconstruir a string com base em uma máscara de letras.
    has_letter = any(c.isalpha() for c in s)

    if not has_letter:
        # Sem letras: inverte a string inteira (fatiamento com passo -1).
        return s[::-1]

    # Com letras: inverte o caso apenas dos caracteres alfabéticos,
    # mantendo os demais na mesma posição.
    flipped = [c.swapcase() if c.isalpha() else c for c in s]
    return "".join(flipped)
