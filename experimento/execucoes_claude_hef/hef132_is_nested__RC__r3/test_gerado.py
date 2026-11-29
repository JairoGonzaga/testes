import pytest
from alvo import is_nested


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_docstring_nested_pair_returns_true():
    assert is_nested('[[]]') is True


def test_r1_docstring_long_invalid_sequence_returns_false():
    assert is_nested('[]]]]]]][[[[[]') is False


def test_r1_docstring_adjacent_pairs_returns_false():
    assert is_nested('[][]') is False


def test_r1_docstring_single_pair_returns_false():
    assert is_nested('[]') is False


def test_r1_docstring_nested_with_sibling_returns_true():
    assert is_nested('[[][]]') is True


def test_r1_docstring_nested_followed_by_unclosed_returns_true():
    assert is_nested('[[]][[') is True


# ---------------------------------------------------------------------------
# R1 — Entradas vazias e sem colchetes de abertura / fechamento
# ---------------------------------------------------------------------------

def test_r1_empty_string_returns_false():
    # Sem aberturas: laço externo não executa, cnt = 0
    assert is_nested('') is False


def test_r1_only_closing_brackets_returns_false():
    # Só fechamentos: nenhum índice de abertura, cnt = 0
    assert is_nested(']]]]') is False


def test_r1_only_opening_brackets_returns_false():
    # Só aberturas: nenhum fechamento disponível, cnt = 0
    assert is_nested('[[[[') is False


def test_r1_single_opening_bracket_returns_false():
    assert is_nested('[') is False


def test_r1_single_closing_bracket_returns_false():
    assert is_nested(']') is False


# ---------------------------------------------------------------------------
# R1 — Caminho do else: qualquer caractere que não seja '[' é tratado como ']'
# ---------------------------------------------------------------------------

def test_r1_non_bracket_character_treated_as_closing_returns_false():
    # 'a' cai no else e vira fechamento; sem aberturas suficientes, cnt = 0
    assert is_nested('a') is False


def test_r1_non_bracket_chars_inside_nesting_still_counted_as_closing():
    # '[', 'x', '[', ']', ']' -> aberturas [0,2]; fechamentos [1,3,4]
    # Ainda assim pareia dois pares e retorna True, comportamento atual
    assert is_nested('[x[]]') is True


def test_r1_space_character_treated_as_closing_returns_false():
    assert is_nested('[ ]') is False


def test_r1_closing_only_plus_one_opening_returns_false():
    assert is_nested('[]]') is False


# ---------------------------------------------------------------------------
# R1 — Caminho do if: contagem de aberturas / fechamentos na ordem correta
# ---------------------------------------------------------------------------

def test_r1_opening_after_closing_does_not_pair():
    # ']' antes de '[': nenhum par válido com o primeiro fechamento
    assert is_nested('][') is False




def test_r1_three_nested_levels_returns_true():
    assert is_nested('[[[]]]') is True


def test_r1_two_nested_pairs_inside_outer_returns_true():
    assert is_nested('[[][][]]') is True


def test_r1_nested_then_extra_closing_returns_true():
    assert is_nested('[[]]]') is True


# ---------------------------------------------------------------------------
# R1 — Valores-limite do contador (cnt >= 2)
# ---------------------------------------------------------------------------

def test_r1_boundary_cnt_one_returns_false():
    # Exatamente um par encaixável: cnt = 1, limite inferior do >= 2
    assert is_nested('[[]') is False


def test_r1_boundary_cnt_two_returns_true():
    # Exatamente dois pares encaixados: cnt = 2, limite do >= 2
    assert is_nested('[[]]') is True


def test_r1_boundary_cnt_zero_returns_false():
    assert is_nested('][') is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite da comparação idx < closing_bracket_index[i]
# ---------------------------------------------------------------------------

def test_r1_closing_index_equal_to_opening_index_not_counted():
    # Índices nunca são iguais na prática, mas valida ordem estrita:
    # fechamento antes da abertura não pareia
    assert is_nested('][]') is False


def test_r1_opening_immediately_before_closing_pairs():
    # idx < closing_index com diferença mínima de 1
    assert is_nested('[]') is False  # só um par, cnt = 1


def test_r1_opening_far_before_closing_pairs():
    assert is_nested('[[ ]]') is True


# ---------------------------------------------------------------------------
# R1 — Limite de índice i < l (sem mais fechamentos disponíveis)
# ---------------------------------------------------------------------------

def test_r1_more_openings_than_closings_stops_at_limit():
    # l = 1 fechamento; segunda abertura não encontra fechamento (i < l falha)
    assert is_nested('[[]') is False


def test_r1_more_closings_than_openings_extra_ignored():
    assert is_nested('[]]]]]') is False


def test_r1_exhausts_closing_list_before_openings_end():
    # Fechamentos acabam antes das aberturas: laço para em i == l
    assert is_nested('[[[]]') is True


# ---------------------------------------------------------------------------
# R1 — Entrada longa e repetitiva (estabilidade de comportamento)
# ---------------------------------------------------------------------------

def test_r1_long_fully_nested_sequence_returns_true():
    assert is_nested('[' * 50 + ']' * 50) is True




def test_r1_long_sequence_with_only_opening_returns_false():
    assert is_nested('[' * 100) is False
