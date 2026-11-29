import pytest
from typing import List, Any

from alvo import filter_integers


# R1 — Filtrar somente inteiros de uma lista de valores Python arbitrários.


def test_r1_docstring_example_mixed_types_returns_only_int():
    # Exemplo literal da docstring: string, float e int
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_r1_docstring_example_multiple_types_returns_ints_in_order():
    # Exemplo literal da docstring: int seguido de str, dict e list
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


def test_r1_empty_list_returns_empty_list():
    # Caminho do laço sem iterações
    assert filter_integers([]) == []


def test_r1_all_integers_returns_same_values_in_order():
    assert filter_integers([10, -3, 0, 7]) == [10, -3, 0, 7]


def test_r1_no_integers_returns_empty_list():
    # Nenhum elemento satisfaz isinstance(x, int)
    assert filter_integers(['a', 'b', 1.5, None, [], {}]) == []


def test_r1_preserves_original_order():
    assert filter_integers([5, 'x', 1, 'y', 3]) == [5, 1, 3]


def test_r1_preserves_duplicates():
    assert filter_integers([2, 2, 'a', 2]) == [2, 2, 2]


def test_r1_does_not_mutate_input_list():
    values = [1, 'a', 2]
    original = list(values)
    filter_integers(values)
    assert values == original


def test_r1_returns_new_list_object():
    values = [1, 2, 3]
    result = filter_integers(values)
    assert result is not values


# Valores-limite do isinstance(x, int)


def test_r1_boolean_true_is_treated_as_int():
    # bool é subclasse de int: o código atual o inclui
    assert filter_integers([True, False, 1]) == [True, False, 1]


def test_r1_float_integral_value_is_excluded():
    # 3.0 é float, não int
    assert filter_integers([3.0, 3]) == [3]


def test_r1_numeric_string_is_excluded():
    assert filter_integers(['1', 1]) == [1]


def test_r1_zero_and_negative_integers_are_included():
    assert filter_integers([0, -1, -100]) == [0, -1, -100]


def test_r1_large_integer_is_included():
    big = 10 ** 30
    assert filter_integers([big, 'x']) == [big]


def test_r1_complex_number_is_excluded():
    assert filter_integers([1j, 4]) == [4]


def test_r1_none_is_excluded():
    assert filter_integers([None, 0]) == [0]


def test_r1_nested_list_of_ints_is_excluded():
    # Elemento é uma lista, não um int; não é achatado
    assert filter_integers([[1, 2], 3]) == [3]


def test_r1_tuple_and_set_are_excluded():
    assert filter_integers([(1,), {2}, 3]) == [3]


def test_r1_bytes_are_excluded():
    assert filter_integers([b'1', 1]) == [1]


# Entradas inválidas / tipos de contêiner


@pytest.mark.parametrize("bad_input", [None, 5, "abc"])
def test_r1_non_iterable_input_raises_type_error(bad_input):
    # Comportamento atual: iterar sobre o argumento levanta TypeError
    with pytest.raises(TypeError):
        filter_integers(bad_input)


def test_r1_tuple_input_is_accepted_and_returns_list():
    result = filter_integers((1, 'a', 2))
    assert result == [1, 2]
    assert isinstance(result, list)


def test_r1_generator_input_is_accepted():
    gen = (x for x in [1, 'a', 2])
    assert filter_integers(gen) == [1, 2]


def test_r1_dict_input_iterates_over_keys():
    # Itera sobre as chaves do dicionário
    assert filter_integers({1: 'a', 'b': 2}) == [1]
