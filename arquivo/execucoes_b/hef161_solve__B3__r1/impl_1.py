def solve(s):
    """Inverte o caso das letras de s; se não houver letras, inverte a string."""
    has_letter = any(c.isalpha() for c in s)
    if not has_letter:
        return s[::-1]
    return "".join(c.swapcase() if c.isalpha() else c for c in s)
