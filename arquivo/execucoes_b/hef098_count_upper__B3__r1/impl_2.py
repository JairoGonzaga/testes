def count_upper(s):
    vowels = frozenset("AEIOU")
    return sum(1 for ch in s[::2] if ch in vowels)
