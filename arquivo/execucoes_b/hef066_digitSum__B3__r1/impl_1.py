def digitSum(s):
    """Return the sum of the ASCII codes of the uppercase characters in s."""
    return sum(ord(c) for c in s if c.isupper())
