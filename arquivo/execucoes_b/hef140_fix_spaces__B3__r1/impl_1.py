import re


def fix_spaces(text):
    """
    Given a string text, replace all spaces in it with underscores,
    and if a string has more than 2 consecutive spaces,
    then replace all consecutive spaces with -
    """
    # Runs of 3 or more spaces become "-"
    text = re.sub(r" {3,}", "-", text)
    # Remaining single or double spaces become "_"
    return text.replace(" ", "_")
