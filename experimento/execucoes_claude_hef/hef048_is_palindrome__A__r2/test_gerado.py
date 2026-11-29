import pytest

from alvo import is_palindrome


# R1 — Checks if given string is a palindrome

def test_r1_empty_string_is_palindrome():
    assert is_palindrome('') is True


def test_r1_odd_length_palindrome():
    assert is_palindrome('aba') is True


def test_r1_repeated_char_palindrome():
    assert is_palindrome('aaaaa') is True


def test_r1_non_palindrome():
    assert is_palindrome('zbcd') is False


def test_r1_single_character_is_palindrome():
    assert is_palindrome('a') is True


def test_r1_even_length_palindrome():
    assert is_palindrome('abba') is True


def test_r1_even_length_non_palindrome():
    assert is_palindrome('abcd') is False


def test_r1_two_equal_characters_is_palindrome():
    assert is_palindrome('aa') is True


def test_r1_two_different_characters_is_not_palindrome():
    assert is_palindrome('ab') is False


def test_r1_palindrome_only_fails_on_last_char_mismatch():
    assert is_palindrome('abca') is False


@pytest.mark.parametrize("text", ['racecar', 'level', 'noon', 'madam'])
def test_r1_multiple_known_palindromes(text):
    assert is_palindrome(text) is True


@pytest.mark.parametrize("text", ['hello', 'python', 'abcde', 'ab'])
def test_r1_multiple_known_non_palindromes(text):
    assert is_palindrome(text) is False
