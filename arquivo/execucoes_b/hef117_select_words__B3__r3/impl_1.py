def select_words(s, n):
    """Given a string s and a natural number n, return a list of all words from
    string s that contain exactly n consonants, in the order they appear in s.
    If s is empty, return an empty list."""
    vowels = set("aeiouAEIOU")
    result = []
    for word in s.split():
        consonants = sum(1 for ch in word if ch.isalpha() and ch not in vowels)
        if consonants == n:
            result.append(word)
    return result
