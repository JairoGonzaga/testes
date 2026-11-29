def eat(number, need, remaining):
    if remaining >= need:
        return [number + need, remaining - need]
    return [number + remaining, 0]
