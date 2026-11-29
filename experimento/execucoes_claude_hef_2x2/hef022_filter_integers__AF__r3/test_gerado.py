import pytest
from alvo import filter_integers


# R1 — Filtrar a lista mantendo apenas inteiros (exemplos da docstring)

def test_r1_mixed_types_keeps_only_integers():
    # Exemplo da docstring: string e float são descartados
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_r1_integers_mixed_with_other_types():
    # Exemplo da docstring: str, dict e list são descartados
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


def test_r1_all_integers_are_kept_in_order():
    assert filter_integers([4, 5, 6]) == [4, 5, 6]


def test_r1_no_integers_returns_empty_list():
    assert filter_integers(['a', 3.14, {}, []]) == []


def test_r1_empty_input_returns_empty_list():
    # Valor-limite: lista vazia
    assert filter_integers([]) == []


def test_r1_negative_and_zero_integers_are_kept():
    # Valores-limite de inteiros: zero e negativos são inteiros
    assert filter_integers([-3, 0, 7]) == [-3, 0, 7]


def test_r1_preserves_order_and_duplicates():
    assert filter_integers([3, 'x', 1, 3, None, 2]) == [3, 1, 3, 2]


def test_r1_returns_list_type():
    result = filter_integers([1, 'a'])
    assert isinstance(result, list)


def test_r1_result_items_are_integers():
    result = filter_integers(['a', 1.0, 2, True, 3])
    assert all(isinstance(v, int) for v in result)
