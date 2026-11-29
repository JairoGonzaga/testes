def get_closest_vowel(word):
    vowels = "aeiouAEIOU"
    # Scan from right to left, skipping the last character (ending vowels don't count)
    # and considering only interior positions (index 1 .. len-2).
    for i in range(len(word) - 2, 0, -1):
        if word[i] in vowels and word[i - 1] not in vowels and word[i + 1] not in vowels:
            return word[i]
    return ""
