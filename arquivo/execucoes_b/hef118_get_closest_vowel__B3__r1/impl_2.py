def get_closest_vowel(word):
    vowels = "aeiouAEIOU"

    def is_vowel(ch):
        return ch in vowels

    def is_consonant(ch):
        return ch.isalpha() and not is_vowel(ch)

    # Scan from the right, skipping the last character (ending vowels don't count),
    # and look for the first vowel whose right neighbour and left neighbour are consonants.
    # Positions are checked with indices so that the first/last characters are excluded.
    for i in range(len(word) - 2, 0, -1):
        if is_vowel(word[i]) and is_consonant(word[i - 1]) and is_consonant(word[i + 1]):
            return word[i]
    return ""
