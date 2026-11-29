def _char_presence(s: str) -> dict:
    presence = {}
    for ch in s:
        presence[ch] = True
    return presence


def same_chars(s0: str, s1: str):
    a = _char_presence(s0)
    b = _char_presence(s1)
    if len(a) != len(b):
        return False
    for ch in a:
        if ch not in b:
            return False
    return True
