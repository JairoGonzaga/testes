def find_max(words):
    """Return the word with the maximum number of unique characters.
    On ties, return the lexicographically smallest word.
    An empty list returns an empty string.
    """
    if not words:
        return ""
    best = words[0]
    best_count = len(set(best))
    for word in words[1:]:
        count = len(set(word))
        if count > best_count or (count == best_count and word < best):
            best = word
            best_count = count
    return best
