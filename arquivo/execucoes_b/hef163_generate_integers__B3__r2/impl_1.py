def generate_integers(a, b):
    lower, upper = min(a, b), max(a, b)
    return [d for d in range(lower, upper + 1) if d % 2 == 0 and d < 10]
