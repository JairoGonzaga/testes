import pytest

from alvo import decode_cyclic, encode_cyclic


# R1 — decode_cyclic recebe uma string codificada por encode_cyclic e devolve a string decodificada.

def test_r1_roundtrip_exact_multiple_of_three():
    original = "abcdef"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_with_remainder_one():
    original = "abcdefg"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_with_remainder_two():
    original = "abcdefgh"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_single_group_of_three():
    original = "abc"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_group_shorter_than_three_unchanged():
    original = "ab"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_single_character():
    original = "x"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_empty_string():
    assert decode_cyclic(encode_cyclic("")) == ""


def test_r1_roundtrip_whitespace_and_punctuation():
    original = "a b, c!"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_unicode_characters():
    original = "çãõéü ñ日本語"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_long_string():
    original = "The quick brown fox jumps over the lazy dog 0123456789" * 10
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_decode_known_encoded_value():
    # encode_cyclic("abcdef") -> "bcaefd"; decodificar deve devolver "abcdef"
    assert decode_cyclic("bcaefd") == "abcdef"


def test_r1_decode_encoded_group_with_remainder():
    # encode_cyclic("abcdefg") -> "bcaefdg"
    assert decode_cyclic("bcaefdg") == "abcdefg"
