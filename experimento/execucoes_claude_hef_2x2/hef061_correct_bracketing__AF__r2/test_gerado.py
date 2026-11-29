import pytest

from alvo import correct_bracketing


# R1 — Exemplos da docstring


def test_r1_single_opening_bracket_is_false():
    assert correct_bracketing("(") is False


def test_r1_simple_pair_is_true():
    assert correct_bracketing("()") is True


def test_r1_nested_pairs_is_true():
    assert correct_bracketing("(()())") is True


def test_r1_closing_before_opening_is_false():
    assert correct_bracketing(")(()") is False


# R1 — Valores-limite e casos derivados da regra "todo '(' tem um ')' correspondente"


def test_r1_single_closing_bracket_is_false():
    assert correct_bracketing(")") is False


def test_r1_empty_string_is_true():
    # Nenhum colchete aberto sem correspondente: vacuamente verdadeiro.
    assert correct_bracketing("") is True


def test_r1_multiple_openings_without_closing_is_false():
    assert correct_bracketing("(((") is False


def test_r1_multiple_closings_without_opening_is_false():
    assert correct_bracketing(")))") is False


def test_r1_two_sequential_pairs_is_true():
    assert correct_bracketing("()()") is True


def test_r1_deeply_nested_is_true():
    assert correct_bracketing("((((()))))") is True


def test_r1_extra_closing_after_balanced_is_false():
    assert correct_bracketing("())") is False


def test_r1_extra_opening_after_balanced_is_false():
    assert correct_bracketing("(()") is False


def test_r1_unbalanced_with_valid_prefix_is_false():
    assert correct_bracketing("()(") is False


def test_r1_closing_first_then_balanced_pair_is_false():
    assert correct_bracketing(")()(") is False


@pytest.mark.parametrize(
    "brackets",
    [
        "(",
        "((",
        "(()",
        "()(",
        ")(",
        ")",
        "))",
        "())",
    ],
)
def test_r1_unbalanced_inputs_are_false(brackets):
    assert correct_bracketing(brackets) is False


@pytest.mark.parametrize(
    "brackets",
    [
        "",
        "()",
        "()()",
        "(())",
        "(()())",
        "((()))",
        "(()()())",
    ],
)
def test_r1_balanced_inputs_are_true(brackets):
    assert correct_bracketing(brackets) is True
