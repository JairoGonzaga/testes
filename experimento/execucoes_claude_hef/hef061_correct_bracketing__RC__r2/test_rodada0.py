"""Testes de regressão para correct_bracketing (HumanEval/61).

Fixam o comportamento atual do código em produção. Qualquer mudança que
altere o resultado para estas entradas fará o teste falhar.
"""
import pytest

from alvo import correct_bracketing


# R1 — Exemplos da docstring


def test_r1_docstring_single_open_bracket_returns_false():
    assert correct_bracketing("(") is False


def test_r1_docstring_empty_pair_returns_true():
    assert correct_bracketing("()") is True


def test_r1_docstring_nested_pairs_returns_true():
    assert correct_bracketing("(()())") is True


def test_r1_docstring_leading_close_returns_false():
    assert correct_bracketing(")(()") is False


# R1 — Caminho: entrada vazia (laço não executa, depth == 0)


def test_r1_empty_string_returns_true():
    assert correct_bracketing("") is True


# R1 — Caminho: fechamento sem abertura (depth < 0 logo na primeira posição)


def test_r1_single_close_bracket_returns_false():
    assert correct_bracketing(")") is False


def test_r1_close_before_open_returns_false_immediately():
    assert correct_bracketing(")(") is False


# R1 — Caminho: depth fica negativo no meio, mas volta a zero no final
# (o código deve retornar False por causa do retorno antecipado)


def test_r1_negative_depth_midway_recovers_still_false():
    assert correct_bracketing("())(") is False


def test_r1_negative_depth_midway_then_balanced_still_false():
    assert correct_bracketing(")()(") is False


# R1 — Caminho: depth termina positivo (aberturas sem fechamento)


def test_r1_unclosed_open_brackets_returns_false():
    assert correct_bracketing("(((") is False


def test_r1_one_extra_open_at_end_returns_false():
    assert correct_bracketing("()(") is False


def test_r1_unclosed_nested_returns_false():
    assert correct_bracketing("(()") is False


# R1 — Caminho: depth termina exatamente em zero (valor-limite de depth == 0)


def test_r1_two_sequential_pairs_returns_true():
    assert correct_bracketing("()()") is True


def test_r1_deep_nesting_balanced_returns_true():
    assert correct_bracketing("((((()))))") is True


def test_r1_nested_then_sequential_returns_true():
    assert correct_bracketing("(()())()") is True


# R1 — Valores-limite de depth: 0 -> 1 -> 0 e 1 -> 0 -> -1


def test_r1_depth_boundary_zero_to_one_and_back():
    assert correct_bracketing("()") is True


def test_r1_depth_boundary_one_to_zero_to_negative():
    assert correct_bracketing("())") is False


def test_r1_depth_boundary_exactly_negative_one_returns_false():
    assert correct_bracketing(")") is False


# R1 — Entradas com exatamente um caractere de cada tipo


def test_r1_single_open_returns_false():
    assert correct_bracketing("(") is False


def test_r1_single_close_only_returns_false():
    assert correct_bracketing(")") is False


# R1 — Entradas inválidas: qualquer caractere que não seja "(" é tratado
# como fechamento pelo else (comportamento atual, fixado aqui)


def test_r1_space_character_treated_as_close_returns_false():
    assert correct_bracketing(" ") is False




def test_r1_letter_treated_as_close_returns_false():
    assert correct_bracketing("a") is False


def test_r1_letter_inside_pair_treated_as_close():
    # "(a)" -> depth: 1, 0 ('a' decrementa), -1 ')' -> False
    assert correct_bracketing("(a)") is False


def test_r1_mixed_invalid_chars_with_valid_pair():
    # "(x)" -> 1, 0 ('x'), -1 -> False
    assert correct_bracketing("(x)") is False


def test_r1_brackets_square_treated_as_close():
    # '[' é tratado como fechamento: depth -1 -> False
    assert correct_bracketing("[") is False


def test_r1_digit_string_returns_false():
    assert correct_bracketing("123") is False


def test_r1_unicode_character_treated_as_close_returns_false():
    assert correct_bracketing("é") is False
