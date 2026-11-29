def total_match(lst1, lst2):
    def char_count(lst):
        return sum(map(len, lst))

    return lst2 if char_count(lst2) < char_count(lst1) else lst1
