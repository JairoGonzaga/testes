import pytest
from alvo import sum_product


# R1 - Exemplos da docstring

def test_r1_empty_list_returns_zero_sum_and_one_product():
    assert sum_product([]) == (0, 1)


def test_r1_example_from_docstring():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


# R1 - Caminho do laço: um único elemento

def test_r1_single_positive_element():
    assert sum_product([5]) == (5, 5)


def test_r1_single_zero_element():
    assert sum_product([0]) == (0, 0)


def test_r1_single_negative_element():
    assert sum_product([-7]) == (-7, -7)


# R1 - Valores-limite de zero no produto e na soma

def test_r1_zero_in_list_makes_product_zero():
    assert sum_product([3, 0, 4]) == (7, 0)


def test_r1_all_zeros():
    assert sum_product([0, 0, 0]) == (0, 0)


def test_r1_zero_first_element():
    assert sum_product([0, 2, 3]) == (5, 0)


def test_r1_zero_last_element():
    assert sum_product([2, 3, 0]) == (5, 0)


# R1 - Sinais negativos

def test_r1_all_negatives():
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_r1_even_number_of_negatives_gives_positive_product():
    assert sum_product([-2, -3]) == (-5, 6)


def test_r1_odd_number_of_negatives_gives_negative_product():
    assert sum_product([-2, -3, -4]) == (-9, -24)


def test_r1_mixed_signs():
    assert sum_product([-1, 2, -3, 4]) == (2, 24)


# R1 - Valor 1 (elemento neutro do produto)

def test_r1_ones_do_not_change_product():
    assert sum_product([1, 1, 1]) == (3, 1)


def test_r1_one_with_other_values():
    assert sum_product([1, 5]) == (6, 5)


# R1 - Soma e produto com valores maiores

def test_r1_larger_values():
    assert sum_product([10, 20, 30]) == (60, 6000)


def test_r1_large_integers_python_arbitrary_precision():
    assert sum_product([10**10, 10**10]) == (2 * 10**10, 10**20)


def test_r1_order_does_not_affect_result():
    assert sum_product([4, 1, 3, 2]) == sum_product([1, 2, 3, 4]) == (10, 24)


# R1 - Preservação do tipo de retorno

def test_r1_returns_tuple_of_two_ints():
    result = sum_product([2, 3])
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert all(isinstance(x, int) for x in result)


# R1 - Entradas inválidas (comportamento atual: sem validação)

def test_r1_none_input_raises_type_error():
    with pytest.raises(TypeError):
        sum_product(None)


def test_r1_non_iterable_input_raises_type_error():
    with pytest.raises(TypeError):
        sum_product(5)


def test_r1_list_with_non_numeric_raises_type_error():
    with pytest.raises(TypeError):
        sum_product([1, "2", 3])


def test_r1_list_with_none_raises_type_error():
    with pytest.raises(TypeError):
        sum_product([1, None])
