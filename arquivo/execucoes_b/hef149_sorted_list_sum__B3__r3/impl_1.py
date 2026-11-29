def sorted_list_sum(lst):
    """Remove strings of odd length and return the rest sorted by
    length, then alphabetically for ties."""
    even_length = [word for word in lst if len(word) % 2 == 0]
    return sorted(even_length, key=lambda word: (len(word), word))
