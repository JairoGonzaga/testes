import hashlib


def _encode_utf8(value):
    return value.encode("utf-8")


def _digest_hex(data):
    return hashlib.new("md5", data).hexdigest()


def string_to_md5(text):
    if text == "":
        return None
    return _digest_hex(_encode_utf8(text))
