def decode_shift(s: str):
    # Exemplos resolvidos à mão:
    # encode_shift("abc") -> "fgh"; decode_shift("fgh") deve dar "abc"
    #   'f' -> (f - 5 - a) mod 26 + a = (5 - 5) mod 26 + a = 'a'
    # encode_shift("xyz") -> "cde"; decode_shift("cde") deve dar "xyz"
    #   'c' -> (2 - 5) mod 26 = 23 -> 'x'
    # encode_shift("a") -> "f"; decode_shift("f") deve dar "a"
    #   'f' -> (5 - 5) mod 26 = 0 -> 'a'
    return "".join([chr(((ord(ch) - 5 - ord("a")) % 26) + ord("a")) for ch in s])
