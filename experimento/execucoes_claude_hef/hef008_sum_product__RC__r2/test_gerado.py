import pytest
from alvo import sum_product


# R1 — Comportamento descrito na docstring

def test_r1_empty_list_returns_zero_sum_and_one_product():
    # Caso da docstring: lista vazia -> soma 0 (elemento neutro da soma) e produto 1
    assert sum_product([]) == (0, 1)


def test_r1_docstring_example_1_2_3_4():
    # Caso da docstring: [1, 2, 3, 4] -> (10, 24)
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_r1_returns_tuple_type():
    result = sum_product([1, 2])
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_r1_single_element_positive():
    # Um único elemento: soma e produto são o próprio elemento
    assert sum_product([5]) == (5, 5)


def test_r1_single_element_zero():
    # Zero como único elemento: soma 0, produto 0
    assert sum_product([0]) == (0, 0)


def test_r1_single_element_negative():
    assert sum_product([-7]) == (-7, -7)


def test_r1_all_positive_values():
    assert sum_product([2, 3, 4]) == (9, 24)


def test_r1_all_negative_values():
    # Produto de três negativos é negativo
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_r1_two_negatives_produce_positive_product():
    assert sum_product([-2, -3]) == (-5, 6)


def test_r1_mixed_positive_and_negative():
    assert sum_product([3, -4, 5]) == (4, -60)


def test_r1_zero_in_list_makes_product_zero():
    # Zero no meio da lista zera o produto mas não afeta a soma
    assert sum_product([1, 0, 3]) == (4, 0)


def test_r1_zero_at_start_of_list():
    assert sum_product([0, 5, 6]) == (11, 0)


def test_r1_zero_at_end_of_list():
    assert sum_product([5, 6, 0]) == (11, 0)


def test_r1_multiple_zeros():
    assert sum_product([0, 0, 0]) == (0, 0)


def test_r1_all_zeros_with_single_value_one():
    assert sum_product([0, 1]) == (1, 0)


def test_r1_one_is_neutral_for_product():
    # 1 não altera o produto, apenas soma 1
    assert sum_product([1, 1, 1]) == (3, 1)


def test_r1_one_with_other_values():
    assert sum_product([1, 4]) == (5, 4)


def test_r1_duplicated_values():
    assert sum_product([2, 2, 2]) == (6, 8)


def test_r1_order_does_not_change_result():
    # Soma e produto são comutativos: a ordem não altera o resultado
    assert sum_product([4, 3, 2, 1]) == sum_product([1, 2, 3, 4]) == (10, 24)


def test_r1_large_integers_no_overflow_in_python():
    # Inteiros de precisão arbitrária do Python
    assert sum_product([10**10, 10**10]) == (2 * 10**10, 10**20)


def test_r1_product_grows_beyond_64_bits():
    values = [2**40, 2**40]
    assert sum_product(values) == (2**41, 2**80)


def test_r1_negative_zero_sum_cancels_out():
    assert sum_product([5, -5]) == (0, -25)


def test_r1_sum_zero_product_nonzero():
    assert sum_product([1, -1, 2, -2]) == (0, 4)


def test_r1_long_list_of_ones():
    assert sum_product([1] * 100) == (100, 1)


def test_r1_long_list_of_twos_product_is_power_of_two():
    assert sum_product([2] * 10) == (20, 1024)


def test_r1_iterable_list_is_consumed_correctly():
    # Garante que a função itera corretamente sobre a lista inteira
    numbers = [1, 2, 3]
    assert sum_product(numbers) == (6, 6)
    # A lista de entrada não deve ser alterada
    assert numbers == [1, 2, 3]


def test_r1_does_not_mutate_input_list():
    numbers = [4, -2, 0]
    sum_product(numbers)
    assert numbers == [4, -2, 0]


def test_r1_result_is_independent_of_repeated_calls():
    # Chamadas sucessivas não compartilham estado
    assert sum_product([1, 2, 3, 4]) == (10, 24)
    assert sum_product([]) == (0, 1)
    assert sum_product([1, 2, 3, 4]) == (10, 24)


# Entradas inválidas / não tratadas pelo código atual

def test_r1_none_input_raises_type_error():
    # Código atual não valida entrada: iterar sobre None levanta TypeError
    with pytest.raises(TypeError):
        sum_product(None)


def test_r1_non_iterable_input_raises_type_error():
    with pytest.raises(TypeError):
        sum_product(5)


def test_r1_string_elements_raise_type_error():
    # Soma de int com str levanta TypeError
    with pytest.raises(TypeError):
        sum_product(["1", "2"])


def test_r1_float_elements_are_accepted_by_implementation():
    # O código não restringe tipos: floats passam e produzem float
    assert sum_product([1.5, 2.5]) == (4.0, 3.75)


def test_r1_none_element_raises_type_error():
    with pytest.raises(TypeError):
        sum_product([1, None, 3])
