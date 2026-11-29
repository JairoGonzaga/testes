def compare(game, guess):
    return [abs(s - g) if s != g else 0 for s, g in zip(game, guess)]
