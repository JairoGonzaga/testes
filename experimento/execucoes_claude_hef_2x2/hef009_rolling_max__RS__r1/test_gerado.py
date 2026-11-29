import pytest
from alvo import rolling_max


# R1 — Máximo acumulado até cada posição da sequência


def test_r1_docstring_example():
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_r1_empty_list_returns_empty_list():
    assert rolling_max([]) == []


def test_r1_single_element_returns_same_element():
    assert rolling_max([5]) == [5]


def test_r1_single_negative_element():
    assert rolling_max([-7]) == [-7]


def test_r1_single_zero_element():
    assert rolling_max([0]) == [0]


def test_r1_strictly_increasing_sequence():
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_r1_strictly_decreasing_sequence_keeps_first_value():
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_r1_constant_sequence():
    assert rolling_max([3, 3, 3, 3]) == [3, 3, 3, 3]


def test_r1_first_element_is_maximum_then_smaller_values():
    assert rolling_max([10, 1, 2, 3]) == [10, 10, 10, 10]


def test_r1_new_maximum_at_last_position():
    assert rolling_max([1, 2, 3, 10]) == [1, 2, 3, 10]


def test_r1_maximum_in_middle_is_retained_until_exceeded():
    assert rolling_max([2, 8, 5, 9, 1]) == [2, 8, 8, 9, 9]


def test_r1_all_negative_values():
    assert rolling_max([-5, -3, -8, -1, -4]) == [-5, -3, -3, -1, -1]


def test_r1_mixed_negative_and_positive_values():
    assert rolling_max([-2, 3, -10, 0, -1]) == [-2, 3, 3, 3, 3]


def test_r1_zero_as_running_maximum_boundary():
    assert rolling_max([-1, 0, -2, 0]) == [-1, 0, 0, 0]


def test_r1_equal_to_current_maximum_does_not_change_result():
    assert rolling_max([4, 4, 2, 4, 6, 6]) == [4, 4, 4, 4, 6, 6]


def test_r1_large_integers():
    big = 10**18
    assert rolling_max([1, big, big - 1, big + 1]) == [1, big, big, big + 1]


def test_r1_result_length_equals_input_length():
    numbers = [9, 1, 7, 3, 8, 2]
    assert len(rolling_max(numbers)) == len(numbers)


def test_r1_returns_new_list_and_does_not_mutate_input():
    numbers = [1, 3, 2]
    original = list(numbers)
    result = rolling_max(numbers)
    assert numbers == original
    assert result is not numbers
    assert result == [1, 3, 3]


def test_r1_returns_list_type():
    assert isinstance(rolling_max([1, 2]), list)


def test_r1_duplicate_maximums_across_sequence():
    assert rolling_max([1, 5, 5, 2, 5]) == [1, 5, 5, 5, 5]


def test_r1_first_element_is_first_output_element():
    assert rolling_max([7, 1, 2])[0] == 7


def test_r1_last_output_equals_global_maximum():
    numbers = [3, 9, 2, 7, 4]
    assert rolling_max(numbers)[-1] == max(numbers)


def test_r1_running_maximum_never_decreases():
    result = rolling_max([5, 2, 8, 1, 9, 0, 3])
    assert all(result[i] <= result[i + 1] for i in range(len(result) - 1))


# Entradas inválidas (o código atual não valida tipos; comportamento fixado)


def test_r1_none_input_raises_type_error():
    with pytest.raises(TypeError):
        rolling_max(None)


def test_r1_non_iterable_input_raises_type_error():
    with pytest.raises(TypeError):
        rolling_max(42)


def test_r1_list_with_none_raises_type_error():
    with pytest.raises(TypeError):
        rolling_max([1, None, 2])


def test_r1_list_with_string_raises_type_error():
    with pytest.raises(TypeError):
        rolling_max([1, "2", 3])
