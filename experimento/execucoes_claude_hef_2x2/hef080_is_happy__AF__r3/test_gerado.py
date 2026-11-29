import pytest
from alvo import is_happy


# R1 — Uma string é "happy" se tiver comprimento de pelo menos 3
# e cada 3 letras consecutivas forem distintas.


# --- R1: comprimento mínimo (fronteira) ---

def test_r1_length_0_is_not_happy():
    assert is_happy("") is False


def test_r1_length_1_is_not_happy():
    assert is_happy("a") is False


def test_r1_length_2_is_not_happy():
    assert is_happy("aa") is False


def test_r1_length_2_distinct_is_not_happy():
    # Comprimento 2 é insuficiente mesmo sem repetição
    assert is_happy("ab") is False


def test_r1_length_3_minimum_boundary_can_be_happy():
    # Primeiro comprimento em que a string pode ser happy
    assert is_happy("adb") is True


# --- R1: todas as janelas de 3 letras consecutivas devem ser distintas ---

def test_r1_three_distinct_letters_is_happy():
    assert is_happy("abc") is True


def test_r1_three_letters_first_two_equal_is_not_happy():
    assert is_happy("aab") is False


def test_r1_three_letters_last_two_equal_is_not_happy():
    assert is_happy("xyy") is False


def test_r1_three_letters_first_and_last_equal_is_not_happy():
    assert is_happy("aba") is False


def test_r1_three_identical_letters_is_not_happy():
    assert is_happy("aaa") is False


def test_r1_length_4_all_distinct_windows_is_happy():
    assert is_happy("abcd") is True


def test_r1_length_4_repeated_pairs_is_not_happy():
    # "aabb": janela "aab" tem repetição
    assert is_happy("aabb") is False


def test_r1_repetition_in_second_window_is_not_happy():
    # janelas: "abc" ok, "bcb" tem repetição (b..b)
    assert is_happy("abcb") is False


def test_r1_repetition_in_last_window_is_not_happy():
    # janelas: "abc" ok, "bca" ok, "cab" ok, "abb" tem repetição
    assert is_happy("abcabb") is False


def test_r1_long_happy_string_is_happy():
    # Janelas de 3 consecutivas sempre distintas
    assert is_happy("abcabcabc") is True


def test_r1_long_string_with_single_bad_window_is_not_happy():
    # Tudo ok exceto a janela "cca" no meio
    assert is_happy("abccab") is False


@pytest.mark.parametrize(
    "s, expected",
    [
        ("a", False),
        ("aa", False),
        ("abcd", True),
        ("aabb", False),
        ("adb", True),
        ("xyy", False),
    ],
)
def test_r1_docstring_examples(s, expected):
    assert is_happy(s) is expected
