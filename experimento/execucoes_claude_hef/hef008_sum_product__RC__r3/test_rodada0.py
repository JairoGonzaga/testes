import pytest
from alvo import sum_product


# R1 — Comportamento descrito na docstring

def test_r1_empty_list_returns_zero_sum_and_one_product():
    assert sum_product([]) == (0, 1)


def test_r1_docstring_example_1_2_3_4():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_r1_single_element_positive():
    assert sum_product([5]) == (5, 5)


def test_r1_single_element_zero():
    assert sum_product([0]) == (0, 0)


def test_r1_single_element_negative():
    assert sum_product([-7]) == (-7, -7)


def test_r1_all_zeros_product_is_zero():
    assert sum_product([0, 0, 0]) == (0, 0)


def test_r1_zero_in_middle_makes_product_zero():
    assert sum_product([3, 0, 4]) == (7, 0)


def test_r1_all_negatives():
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_r1_even_number_of_negatives_product_positive():
    assert sum_product([-2, -3]) == (-5, 6)


def test_r1_odd_number_of_negatives_product_negative():
    assert sum_product([-2, -3, -4]) == (-9, -24)


def test_r1_mixed_signs():
    assert sum_product([-1, 2, -3, 4]) == (2, 24)


def test_r1_one_is_neutral_for_product():
    assert sum_product([1, 1, 1]) == (3, 1)


def test_r1_sum_cancels_to_zero_product_nonzero():
    assert sum_product([5, -5]) == (0, -25)


def test_r1_large_values():
    assert sum_product([1000, 2000, 3000]) == (6000, 6000000000)


def test_r1_large_list_of_ones():
    assert sum_product([1] * 1000) == (1000, 1)


def test_r1_result_is_tuple_of_two_ints():
    result = sum_product([2, 3])
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert all(isinstance(v, int) for v in result)


def test_r1_does_not_mutate_input():
    data = [1, 2, 3]
    sum_product(data)
    assert data == [1, 2, 3]


def test_r1_order_independent_results():
    assert sum_product([4, 1, 3, 2]) == sum_product([1, 2, 3, 4]) == (10, 24)


# Entradas inválidas: o código atual não faz validação, então
# qualquer valor não inteiro cai nas operações aritméticas do Python.

def test_r1_invalid_none_raises_type_error():
    with pytest.raises(TypeError):
        sum_product(None)


def test_r1_invalid_string_element_raises_type_error():
    with pytest.raises(TypeError):
        sum_product([1, "2", 3])


def test_r1_invalid_non_iterable_raises_type_error():
    with pytest.raises(TypeError):
        sum_product(5)
