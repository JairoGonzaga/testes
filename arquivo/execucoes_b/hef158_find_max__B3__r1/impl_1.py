def find_max(words):
    """Return the word with the maximum number of unique characters.
    On ties, return the lexicographically smallest word.
    """
    best = None
    best_count = -1
    for word in words:
        count = len(set(word))
        if count > best_count or (count == best_count and word < best):
            best = word
            best_count = count
    return best if best is not None else ""
