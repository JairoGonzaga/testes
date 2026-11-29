def get_closest_vowel(word):
    vowels = "aeiouAEIOU"
    # Scan from the right, ignoring the last character (ending vowels don't count)
    # and needing a consonant on both sides of the vowel.
    for i in range(len(word) - 2, 0, -1):
        if (word[i] in vowels
                and word[i - 1] not in vowels
                and word[i + 1] not in vowels):
            return word[i]
    return ""
