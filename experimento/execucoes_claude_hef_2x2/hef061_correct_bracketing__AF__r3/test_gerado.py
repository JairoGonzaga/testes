import pytest

from alvo import correct_bracketing


# R1 — Exemplos da docstring


def test_r1_single_open_bracket_is_false():
    assert correct_bracketing("(") is False


def test_r1_simple_pair_is_true():
    assert correct_bracketing("()") is True


def test_r1_nested_pairs_is_true():
    assert correct_bracketing("(()())") is True


def test_r1_closing_before_opening_is_false():
    assert correct_bracketing(")(()") is False


# R1 — Valores-limite e casos de fronteira


def test_r1_single_closing_bracket_is_false():
    assert correct_bracketing(")") is False


def test_r1_empty_string_is_true():
    # Sem brackets abertos sem par: condição vacuamente satisfeita.
    assert correct_bracketing("") is True


def test_r1_two_closings_no_openings_is_false():
    assert correct_bracketing("))") is False


def test_r1_two_openings_no_closings_is_false():
    assert correct_bracketing("((") is False


def test_r1_closing_then_opening_pair_is_false():
    # Fecha antes de abrir, mesmo havendo um par posterior.
    assert correct_bracketing(")(") is False


def test_r1_deeply_nested_is_true():
    assert correct_bracketing("((((()))))") is True


def test_r1_sequential_pairs_is_true():
    assert correct_bracketing("()()()") is True


def test_r1_unbalanced_extra_opening_at_end_is_false():
    assert correct_bracketing("(()())(") is False


def test_r1_unbalanced_extra_closing_at_end_is_false():
    assert correct_bracketing("(()()))") is False


@pytest.mark.parametrize(
    "brackets, expected",
    [
        ("()", True),
        ("(())", True),
        ("(()", False),
        ("())", False),
        (")()(", False),
        ("((()))()", True),
    ],
)
def test_r1_parametrized_cases(brackets, expected):
    assert correct_bracketing(brackets) is expected
