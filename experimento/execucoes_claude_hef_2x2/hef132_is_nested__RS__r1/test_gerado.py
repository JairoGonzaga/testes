import pytest
from alvo import is_nested


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_docstring_example_nested_basic_true():
    assert is_nested('[[]]') is True


def test_r1_docstring_example_long_invalid_false():
    assert is_nested('[]]]]]]][[[[[]') is False


def test_r1_docstring_example_sequential_pairs_false():
    assert is_nested('[][]') is False


def test_r1_docstring_example_single_pair_false():
    assert is_nested('[]') is False


def test_r1_docstring_example_nested_with_sibling_true():
    assert is_nested('[[][]]') is True


def test_r1_docstring_example_nested_then_open_true():
    assert is_nested('[[]][[') is True


# ---------------------------------------------------------------------------
# R1 — Caminhos do código: laço de coleta de índices (if/else)
# ---------------------------------------------------------------------------

def test_r1_only_opening_brackets_false():
    # Só '[': nenhum fechamento, cnt permanece 0
    assert is_nested('[[[[') is False


def test_r1_only_closing_brackets_false():
    # Só ']': nenhum abertura, laço externo não executa
    assert is_nested(']]]]') is False


def test_r1_single_opening_bracket_false():
    assert is_nested('[') is False


def test_r1_single_closing_bracket_false():
    assert is_nested(']') is False


def test_r1_empty_string_false():
    # Entrada vazia: ambos os vetores vazios, retorno False
    assert is_nested('') is False


def test_r1_other_characters_treated_as_closing():
    # Qualquer caractere diferente de '[' cai no else (fechamento)
    assert is_nested('[[ab]]') is True


def test_r1_other_characters_only_false():
    assert is_nested('abc') is False


def test_r1_space_treated_as_closing_false():
    assert is_nested('[ ]') is False


# ---------------------------------------------------------------------------
# R1 — Caminhos do código: condição `i < l and idx < closing[i]`
# ---------------------------------------------------------------------------

def test_r1_opening_after_all_closings_not_counted():
    # Abertura posterior a todos os fechamentos não conta
    assert is_nested('][[') is False


def test_r1_opening_equal_index_boundary_not_counted():
    # idx == closing[i] não satisfaz idx < closing[i] (limite estrito)
    assert is_nested('[]') is False


def test_r1_boundary_one_pair_then_extra_closing_false():
    # Um par válido apenas: cnt = 1 (limite inferior de cnt >= 2)
    assert is_nested('[]]') is False


def test_r1_boundary_exactly_two_matches_true():
    # cnt == 2 (limite exato de cnt >= 2)
    assert is_nested('[[]]') is True


def test_r1_more_closings_than_openings_nested_true():
    # i < l falha quando fechamentos acabam, mas já há dois casamentos
    assert is_nested('[[]]]]') is True


def test_r1_more_openings_than_closings_true_when_two_match():
    assert is_nested('[[[]]') is True


def test_r1_more_openings_than_closings_false_when_one_match():
    assert is_nested('[[[]') is False


def test_r1_closing_exhausted_guard_prevents_index_error():
    # Muitas aberturas e poucos fechamentos: i < l protege o acesso
    assert is_nested('[[[[]') is False


def test_r1_three_nested_levels_true():
    assert is_nested('[[[]]]') is True


def test_r1_deeply_nested_true():
    assert is_nested('[[[[[]]]]]') is True


# ---------------------------------------------------------------------------
# R1 — Caminhos do código: retorno `cnt >= 2` (limites)
# ---------------------------------------------------------------------------

def test_r1_return_cnt_zero_false():
    assert is_nested(']') is False


def test_r1_return_cnt_one_false():
    assert is_nested('[]') is False


def test_r1_return_cnt_two_true():
    assert is_nested('[[]]') is True


def test_r1_return_cnt_greater_than_two_true():
    assert is_nested('[[[]]]') is True


# ---------------------------------------------------------------------------
# R1 — Entradas mistas e sequências independentes
# ---------------------------------------------------------------------------

def test_r1_two_independent_pairs_false():
    assert is_nested('[][][]') is False


def test_r1_independent_pairs_then_nested_true():
    assert is_nested('[][[]]') is True


def test_r1_nested_then_independent_pairs_true():
    assert is_nested('[[]][]') is True
