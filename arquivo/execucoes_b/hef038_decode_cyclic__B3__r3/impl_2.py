import re


def _rotate_back(match):
    group = match.group(0)
    return group[-1] + group[:-1]


def decode_cyclic(s: str):
    """
    takes as input string encoded with encode_cyclic function. Returns decoded string.
    """
    return re.sub(r"[\s\S]{3}", _rotate_back, s)
