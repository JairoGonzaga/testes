import pytest
from alvo import triangle_area


# R1: área = a * h / 2.0 (exemplo da docstring)

def test_r1_docstring_example():
    assert triangle_area(5, 3) == 7.5


def test_r1_returns_float_type():
    assert isinstance(triangle_area(5, 3), float)


def test_r1_formula_integer_inputs():
    assert triangle_area(4, 6) == 12.0


def test_r1_formula_odd_product_gives_half():
    assert triangle_area(3, 3) == 4.5


def test_r1_formula_float_inputs():
    assert triangle_area(2.5, 4.0) == 5.0


def test_r1_formula_fractional_result():
    assert triangle_area(1.5, 1.0) == 0.75


def test_r1_base_one_height_one():
    assert triangle_area(1, 1) == 0.5


def test_r1_symmetric_in_arguments():
    assert triangle_area(3, 7) == triangle_area(7, 3)


def test_r1_zero_base_returns_zero():
    assert triangle_area(0, 10) == 0.0


def test_r1_zero_height_returns_zero():
    assert triangle_area(10, 0) == 0.0


def test_r1_both_zero_returns_zero():
    assert triangle_area(0, 0) == 0.0


def test_r1_negative_base_returns_negative():
    assert triangle_area(-5, 3) == -7.5


def test_r1_negative_height_returns_negative():
    assert triangle_area(5, -3) == -7.5


def test_r1_both_negative_returns_positive():
    assert triangle_area(-5, -3) == 7.5


def test_r1_large_values():
    assert triangle_area(1e6, 2e6) == 1e12


def test_r1_very_small_values():
    assert triangle_area(1e-6, 1e-6) == 5e-13


def test_r1_result_is_exact_for_power_of_two_inputs():
    assert triangle_area(8, 4) == 16.0


def test_r1_non_numeric_string_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area("5", 3)


def test_r1_none_argument_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(None, 3)


def test_r1_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(5)


def test_r1_no_arguments_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area()


def test_r1_too_many_arguments_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(5, 3, 1)
