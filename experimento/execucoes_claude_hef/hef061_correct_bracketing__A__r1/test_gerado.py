import pytest

from alvo import correct_bracketing


# R1 — Exemplos da docstring


def test_r1_single_open_bracket_returns_false():
    # Um parêntese de abertura sem fechamento correspondente
    assert correct_bracketing("(") is False


def test_r1_matched_pair_returns_true():
    assert correct_bracketing("()") is True


def test_r1_nested_matched_brackets_returns_true():
    assert correct_bracketing("(()())") is True


def test_r1_closing_before_opening_returns_false():
    # Um fechamento aparece antes de qualquer abertura correspondente
    assert correct_bracketing(")(()") is False


# R1 — Fronteiras e casos derivados diretamente da regra
# "todo parêntese de abertura tem um fechamento correspondente"


def test_r1_single_closing_bracket_returns_false():
    # Fechamento sem abertura correspondente
    assert correct_bracketing(")") is False


def test_r1_two_open_brackets_returns_false():
    assert correct_bracketing("((") is False


def test_r1_two_closing_brackets_returns_false():
    assert correct_bracketing("))") is False


def test_r1_unmatched_open_after_balanced_prefix_returns_false():
    # "()(" : o último "(" não tem fechamento correspondente
    assert correct_bracketing("()(") is False


def test_r1_sequence_of_separate_pairs_returns_true():
    assert correct_bracketing("()()") is True


def test_r1_deeply_nested_returns_true():
    assert correct_bracketing("((()))") is True


def test_r1_nested_then_sequential_returns_true():
    assert correct_bracketing("(()())()") is True


def test_r1_extra_closing_after_balanced_returns_false():
    # "())" : há um fechamento extra sem abertura correspondente
    assert correct_bracketing("())") is False


def test_r1_inner_closing_before_open_returns_false():
    # "())(" : fechamento sem abertura seguido de abertura sem fechamento
    assert correct_bracketing("())(") is False


@pytest.mark.parametrize("brackets", ["(", ")", "((", "))", "()(", "())", ")("])
def test_r1_unbalanced_inputs_return_false(brackets):
    assert correct_bracketing(brackets) is False


@pytest.mark.parametrize("brackets", ["()", "(())", "()()", "((()))", "(()())()"])
def test_r1_balanced_inputs_return_true(brackets):
    assert correct_bracketing(brackets) is True
