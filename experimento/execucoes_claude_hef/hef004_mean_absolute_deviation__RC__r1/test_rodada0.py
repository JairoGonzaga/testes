import pytest
from alvo import mean_absolute_deviation


# R1 — MAD = média de |x - x_mean| em torno da média do conjunto


def test_r1_docstring_example_returns_1_0():
    # Exemplo literal da docstring
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_r1_single_element_returns_zero():
    # Único elemento: média = elemento, desvio = 0
    assert mean_absolute_deviation([5.0]) == 0.0


def test_r1_all_equal_elements_returns_zero():
    assert mean_absolute_deviation([2.5, 2.5, 2.5, 2.5]) == 0.0


def test_r1_two_elements_symmetric_around_mean():
    # média 2.0; desvios |1-2|=1 e |3-2|=1 -> média 1.0
    assert mean_absolute_deviation([1.0, 3.0]) == 1.0


def test_r1_two_elements_asymmetric():
    # média 3.0; desvios 2 e 2 -> 2.0
    assert mean_absolute_deviation([1.0, 5.0]) == 2.0


def test_r1_uses_absolute_value_negative_numbers():
    # média -2.0; desvios |-4-(-2)|=2, |0-(-2)|=2 -> 2.0
    assert mean_absolute_deviation([-4.0, 0.0]) == 2.0


def test_r1_mixed_positive_and_negative():
    # média 0.0; desvios 1,1,1,1 -> 1.0
    assert mean_absolute_deviation([-1.0, 1.0, -1.0, 1.0]) == 1.0


def test_r1_all_negative_numbers():
    # média -3.0; desvios 1,0,1 -> 2/3
    result = mean_absolute_deviation([-4.0, -3.0, -2.0])
    assert result == pytest.approx(2.0 / 3.0)


def test_r1_integers_are_accepted():
    # média 2.0; desvios 1,0,1 -> 2/3
    result = mean_absolute_deviation([1, 2, 3])
    assert result == pytest.approx(2.0 / 3.0)




def test_r1_result_is_nonnegative_for_varied_input():
    result = mean_absolute_deviation([0.1, -7.3, 22.0, 5.5])
    assert result >= 0.0


def test_r1_large_list_of_equal_values_returns_zero():
    assert mean_absolute_deviation([7.0] * 1000) == 0.0


def test_r1_large_range_known_result():
    # Valores 0..9: média 4.5; desvios médios = 2.5
    result = mean_absolute_deviation([float(i) for i in range(10)])
    assert result == pytest.approx(2.5)


def test_r1_returns_float_type():
    result = mean_absolute_deviation([1.0, 2.0, 3.0])
    assert isinstance(result, float)


# Entradas inválidas: o código não as trata explicitamente.
# Lista vazia causa divisão por zero no cálculo da média.

def test_r1_empty_list_raises_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])


def test_r1_non_numeric_element_raises_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation([1.0, "a", 3.0])


def test_r1_none_input_raises_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation(None)
