def sorted_list_sum(lst):
    """Remove strings with odd length and return the rest sorted by
    length, then alphabetically for equal lengths."""
    even_length_words = [word for word in lst if len(word) % 2 == 0]
    return sorted(even_length_words, key=lambda word: (len(word), word))
