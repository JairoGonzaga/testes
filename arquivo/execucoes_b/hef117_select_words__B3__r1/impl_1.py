def select_words(s, n):
    vowels = set("aeiouAEIOU")
    result = []
    for word in s.split():
        consonants = sum(1 for ch in word if ch.isalpha() and ch not in vowels)
        if consonants == n:
            result.append(word)
    return result
