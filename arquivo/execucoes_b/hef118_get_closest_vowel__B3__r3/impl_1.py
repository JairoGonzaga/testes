def get_closest_vowel(word):
    vowels = "aeiouAEIOU"
    # Search from the right, skipping the last character (ending vowels don't count)
    # and stopping before the first character (beginning vowels don't count).
    for i in range(len(word) - 2, 0, -1):
        if (
            word[i] in vowels
            and word[i - 1] not in vowels
            and word[i + 1] not in vowels
        ):
            return word[i]
    return ""
