import pytest

from alvo import is_palindrome


# R1 — Verifica se a string fornecida é um palíndromo


def test_r1_empty_string_is_palindrome():
    assert is_palindrome('') is True


def test_r1_single_char_is_palindrome():
    assert is_palindrome('a') is True


def test_r1_two_equal_chars_is_palindrome():
    assert is_palindrome('aa') is True


def test_r1_two_different_chars_is_not_palindrome():
    assert is_palindrome('ab') is False


def test_r1_odd_length_palindrome():
    assert is_palindrome('aba') is True


def test_r1_even_length_palindrome():
    assert is_palindrome('abba') is True


def test_r1_all_same_chars_is_palindrome():
    assert is_palindrome('aaaaa') is True


def test_r1_non_palindrome_from_docstring():
    assert is_palindrome('zbcd') is False


def test_r1_mismatch_in_first_pair_returns_false():
    assert is_palindrome('xbcb') is False


def test_r1_mismatch_in_last_pair_returns_false():
    assert is_palindrome('bcbx') is False


def test_r1_mismatch_in_middle_of_odd_length_is_not_detected_by_first_check():
    # Verifica que o laço compara pares simétricos e detecta a falha
    assert is_palindrome('abcda') is False


def test_r1_mismatch_only_in_second_half_returns_false():
    assert is_palindrome('abcdba') is False


def test_r1_case_sensitive_uppercase_vs_lowercase():
    # O código compara caracteres exatamente; 'Aa' não é palíndromo
    assert is_palindrome('Aa') is False


def test_r1_case_sensitive_mixed_string():
    assert is_palindrome('Aba') is False


def test_r1_whitespace_is_significant():
    assert is_palindrome('a a') is True
    assert is_palindrome('a  a') is True
    assert is_palindrome(' a') is False


def test_r1_space_only_string_is_palindrome():
    assert is_palindrome('   ') is True


def test_r1_punctuation_is_significant():
    assert is_palindrome('a,a') is True
    assert is_palindrome('a,b') is False


def test_r1_digits_as_string():
    assert is_palindrome('12321') is True
    assert is_palindrome('12345') is False


def test_r1_unicode_palindrome():
    assert is_palindrome('ação') is False
    assert is_palindrome('ótó') is True


def test_r1_long_palindrome():
    text = 'ab' * 500 + 'c' + 'ba' * 500
    assert is_palindrome(text) is True


def test_r1_long_non_palindrome_mismatch_at_end():
    text = 'a' * 1000 + 'b'
    assert is_palindrome(text) is False


def test_r1_long_non_palindrome_mismatch_at_center():
    text = 'a' * 500 + 'b' + 'a' * 499
    assert is_palindrome(text) is False


@pytest.mark.parametrize(
    "text, expected",
    [
        ('', True),
        ('a', True),
        ('aa', True),
        ('ab', False),
        ('aba', True),
        ('abb', False),
        ('abba', True),
        ('abca', False),
        ('aaaaa', True),
        ('zbcd', False),
    ],
)
def test_r1_parametrized_boundary_and_typical_cases(text, expected):
    assert is_palindrome(text) is expected
