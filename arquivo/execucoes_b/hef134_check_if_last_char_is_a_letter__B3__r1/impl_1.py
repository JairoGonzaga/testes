def check_if_last_char_is_a_letter(txt):
    if not txt or txt[-1] == " ":
        return False
    if not txt[-1].isalpha():
        return False
    words = txt.split(" ")
    last_word = words[-1]
    return len(last_word) == 1
