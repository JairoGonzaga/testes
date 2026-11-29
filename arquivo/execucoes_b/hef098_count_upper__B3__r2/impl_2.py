def count_upper(s):
    vowels = frozenset("AEIOU")
    return sum(1 for idx, ch in enumerate(s) if idx % 2 == 0 and ch in vowels)
