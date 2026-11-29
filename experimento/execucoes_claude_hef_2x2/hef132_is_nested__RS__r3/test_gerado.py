import pytest
from alvo import is_nested


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (valores canônicos)
# ---------------------------------------------------------------------------

def test_r1_docstring_nested_basic_true():
    assert is_nested('[[]]') is True


def test_r1_docstring_long_mismatch_false():
    assert is_nested('[]]]]]]][[[[[]') is False


def test_r1_docstring_adjacent_pairs_false():
    assert is_nested('[][]') is False


def test_r1_docstring_single_pair_false():
    assert is_nested('[]') is False


def test_r1_docstring_nested_with_sibling_true():
    assert is_nested('[[][]]') is True


def test_r1_docstring_nested_then_open_true():
    assert is_nested('[[]][[') is True


# ---------------------------------------------------------------------------
# R1 - Caminho: string vazia (laços não executam, cnt = 0)
# ---------------------------------------------------------------------------

def test_r1_empty_string_false():
    assert is_nested('') is False


# ---------------------------------------------------------------------------
# R1 - Caminho: somente abertura (closing_bracket_index vazio, l = 0)
# ---------------------------------------------------------------------------

def test_r1_only_opening_brackets_false():
    assert is_nested('[') is False


def test_r1_many_opening_brackets_false():
    assert is_nested('[[[[') is False


# ---------------------------------------------------------------------------
# R1 - Caminho: somente fechamento (opening_bracket_index vazio)
# ---------------------------------------------------------------------------

def test_r1_only_closing_brackets_false():
    assert is_nested(']') is False


def test_r1_many_closing_brackets_false():
    assert is_nested(']]]]') is False


# ---------------------------------------------------------------------------
# R1 - Caminho: `i < l` falso (fechamentos esgotados antes das aberturas)
# ---------------------------------------------------------------------------

def test_r1_closing_exhausted_before_openings_false():
    assert is_nested('][[[') is False


def test_r1_closing_exhausted_with_extra_openings_false():
    assert is_nested('[]][[[') is False


# ---------------------------------------------------------------------------
# R1 - Caminho: `idx < closing_bracket_index[i]` falso
# (abertura posterior ao fechamento correspondente)
# ---------------------------------------------------------------------------

def test_r1_opening_after_closing_no_match_false():
    assert is_nested('][') is False


def test_r1_reversed_pairs_false():
    assert is_nested('][][') is False


# ---------------------------------------------------------------------------
# R1 - Limite: cnt == 1 (exatamente um par válido) -> False
# ---------------------------------------------------------------------------

def test_r1_boundary_cnt_exactly_one_false():
    assert is_nested('[]') is False


def test_r1_boundary_cnt_one_with_trailing_closing_false():
    assert is_nested('[]]') is False


# ---------------------------------------------------------------------------
# R1 - Limite: cnt == 2 (menor valor verdadeiro) -> True
# ---------------------------------------------------------------------------

def test_r1_boundary_cnt_exactly_two_true():
    assert is_nested('[[]]') is True


def test_r1_boundary_cnt_two_with_extra_closing_true():
    assert is_nested('[[]]]') is True


# ---------------------------------------------------------------------------
# R1 - Caminho: cnt > 2 (mais de dois pares casados) -> True
# ---------------------------------------------------------------------------

def test_r1_three_matched_pairs_true():
    assert is_nested('[[[]]]') is True


def test_r1_deep_nesting_true():
    assert is_nested('[[[[]]]]') is True


def test_r1_multiple_nested_groups_true():
    assert is_nested('[[]][[]]') is True


# ---------------------------------------------------------------------------
# R1 - Caracteres que não são '[' são tratados como fechamento (else)
# ---------------------------------------------------------------------------

def test_r1_non_bracket_char_treated_as_closing_nested_true():
    assert is_nested('[[a]]') is True


def test_r1_non_bracket_char_only_false():
    assert is_nested('a') is False


def test_r1_space_treated_as_closing_false():
    assert is_nested('[ ]') is False


def test_r1_parenthesis_treated_as_closing_false():
    assert is_nested('(') is False


# ---------------------------------------------------------------------------
# R1 - Entradas com pares casados mas sem aninhamento efetivo
# ---------------------------------------------------------------------------

def test_r1_sequential_pairs_no_nesting_false():
    assert is_nested('[][][]') is False


def test_r1_pairs_with_leading_closing_false():
    assert is_nested(']][]') is False
