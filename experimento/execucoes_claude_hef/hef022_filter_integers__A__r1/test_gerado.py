import pytest
from alvo import filter_integers


# R1 — Filtrar a lista mantendo apenas inteiros (exemplos da docstring)

def test_r1_mixed_types_keeps_only_integers():
    # Exemplo da docstring: strings e floats são descartados
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_r1_integers_mixed_with_other_types():
    # Exemplo da docstring: string, dict e list são descartados
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


def test_r1_all_integers_are_kept_in_order():
    assert filter_integers([4, 1, 7]) == [4, 1, 7]


def test_r1_no_integers_returns_empty_list():
    assert filter_integers(['a', 3.14, {}, []]) == []


def test_r1_empty_input_returns_empty_list():
    # Valor-limite: lista vazia
    assert filter_integers([]) == []


def test_r1_negative_and_zero_integers_are_kept():
    # Valores-limite de inteiros: zero e negativos são inteiros
    assert filter_integers([0, -1, -42, 5]) == [0, -1, -42, 5]


def test_r1_float_with_integer_value_is_discarded():
    # Floats são descartados mesmo quando representam um valor inteiro
    assert filter_integers([1.0, 2, 3.5]) == [2]


def test_r1_booleans_are_not_integers():
    # Entrada inválida: True/False não são inteiros para o filtro
    assert filter_integers([True, False, 1]) == [1]


def test_r1_none_and_nested_lists_are_discarded():
    assert filter_integers([None, [1, 2], 3, (4,)]) == [3]


def test_r1_output_is_a_list():
    result = filter_integers([1, 'x', 2])
    assert isinstance(result, list)
    assert all(isinstance(v, int) for v in result)
