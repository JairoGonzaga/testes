"""Testes de regressão para correct_bracketing.

Fixam o comportamento atual da função. Qualquer mudança futura que altere
o resultado para estas entradas fará o teste falhar.
"""
import pytest

from alvo import correct_bracketing


# R1 — Exemplos da docstring


def test_r1_docstring_single_open_bracket_returns_false():
    assert correct_bracketing("<") is False


def test_r1_docstring_matched_pair_returns_true():
    assert correct_bracketing("<>") is True


def test_r1_docstring_nested_balanced_returns_true():
    assert correct_bracketing("<<><>>") is True


def test_r1_docstring_leading_close_returns_false():
    assert correct_bracketing("><<>") is False


# R1 — Caminho do if (b == "<") e do else (b != "<")


def test_r1_only_open_brackets_returns_false():
    assert correct_bracketing("<<<") is False


def test_r1_only_close_brackets_returns_false():
    assert correct_bracketing(">>>") is False


def test_r1_single_close_bracket_returns_false():
    assert correct_bracketing(">") is False


def test_r1_open_then_close_mixed_order_returns_true():
    assert correct_bracketing("<>") is True


# R1 — Valores-limite de depth < 0 (retorno antecipado)


def test_r1_first_char_close_triggers_early_false():
    # depth vai a -1 na primeira iteração
    assert correct_bracketing(">") is False


def test_r1_depth_exactly_zero_then_negative_returns_false():
    # depth chega a 0 e depois a -1
    assert correct_bracketing("<>>") is False


def test_r1_depth_hits_minus_one_midway_returns_false():
    # depth = 0 após "<>", depois -1 em ">"
    assert correct_bracketing("<>>" + "<") is False


def test_r1_depth_zero_boundary_not_negative_returns_true():
    # depth nunca fica negativo e termina em 0
    assert correct_bracketing("<><>") is True


def test_r1_depth_one_above_zero_not_negative_returns_false():
    # depth termina em 1: não é negativo, mas não é 0
    assert correct_bracketing("<<>") is False


def test_r1_depth_stays_nonnegative_then_returns_to_zero():
    assert correct_bracketing("<<>>") is True


# R1 — Valores-limite do retorno final (depth == 0)


def test_r1_final_depth_zero_returns_true():
    assert correct_bracketing("<<>>") is True


def test_r1_final_depth_positive_returns_false():
    assert correct_bracketing("<<><") is False


def test_r1_final_depth_one_returns_false():
    assert correct_bracketing("<") is False


# R1 — Entradas vazias e de borda


def test_r1_empty_string_returns_true():
    assert correct_bracketing("") is True


def test_r1_single_char_open_returns_false():
    assert correct_bracketing("<") is False


def test_r1_single_char_close_returns_false():
    assert correct_bracketing(">") is False


# R1 — Entradas inválidas (caracteres que não são "<" nem ">")
# O código trata qualquer caractere diferente de "<" como fechamento.


def test_r1_invalid_char_treated_as_close_returns_false_alone():
    assert correct_bracketing("a") is False


def test_r1_invalid_char_treated_as_close_after_open_returns_true():
    # "x" conta como fechamento, então "<x" fecha o par
    assert correct_bracketing("<x") is True


def test_r1_space_treated_as_close_returns_false_alone():
    assert correct_bracketing(" ") is False


def test_r1_digit_treated_as_close_after_open_returns_true():
    assert correct_bracketing("<1") is True




def test_r1_invalid_chars_breaking_balance_returns_false():
    assert correct_bracketing("<a>>") is False


# R1 — Padrões longos e profundidade alta


def test_r1_deep_nesting_balanced_returns_true():
    s = "<" * 100 + ">" * 100
    assert correct_bracketing(s) is True


def test_r1_deep_nesting_unbalanced_returns_false():
    s = "<" * 100 + ">" * 99
    assert correct_bracketing(s) is False


def test_r1_many_sequential_pairs_returns_true():
    assert correct_bracketing("<>" * 50) is True


def test_r1_many_sequential_pairs_with_extra_close_returns_false():
    assert correct_bracketing("<>" * 50 + ">") is False
