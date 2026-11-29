def check_if_last_char_is_a_letter(txt):
    if not txt or txt[-1] == " " or not txt[-1].isalpha():
        return False
    parts = txt.split(" ")
    last_word = parts[-1]
    return len(last_word) == 1
