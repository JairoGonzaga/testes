import math

import pytest

from alvo import triangle_area


# R1 - Area de triangulo = a * h / 2.0 (exemplo da docstring)

def test_r1_docstring_example_returns_7_5():
    assert triangle_area(5, 3) == 7.5


def test_r1_returns_float_type_for_integer_inputs():
    result = triangle_area(5, 3)
    assert isinstance(result, float)


def test_r1_formula_base_times_height_divided_by_two():
    assert triangle_area(10, 4) == 20.0


def test_r1_integer_inputs_with_odd_product_produce_fractional_result():
    assert triangle_area(3, 3) == 4.5


def test_r1_float_inputs():
    assert triangle_area(2.5, 4.0) == 5.0


def test_r1_fractional_float_inputs():
    assert triangle_area(1.5, 2.5) == pytest.approx(1.875)


def test_r1_symmetric_in_arguments_multiplication():
    assert triangle_area(3, 7) == triangle_area(7, 3)


def test_r1_commutative_for_floats():
    assert triangle_area(2.2, 5.5) == triangle_area(5.5, 2.2)


# R1 - valores-limite

def test_r1_zero_base_returns_zero():
    assert triangle_area(0, 10) == 0.0


def test_r1_zero_height_returns_zero():
    assert triangle_area(10, 0) == 0.0


def test_r1_both_zero_returns_zero():
    assert triangle_area(0, 0) == 0.0


def test_r1_unit_inputs():
    assert triangle_area(1, 1) == 0.5


def test_r1_smallest_positive_float_inputs():
    assert triangle_area(1e-300, 1e-300) == pytest.approx(5e-601, abs=0.0) or \
        triangle_area(1e-300, 1e-300) == 0.0


def test_r1_large_integer_inputs():
    assert triangle_area(10**6, 10**6) == 5e11


def test_r1_large_float_inputs():
    assert triangle_area(1e10, 2e10) == 1e20


# R1 - entradas negativas (o codigo nao valida; retorna o produto/2 com sinal)

def test_r1_negative_base_returns_negative_area():
    assert triangle_area(-5, 3) == -7.5


def test_r1_negative_height_returns_negative_area():
    assert triangle_area(5, -3) == -7.5


def test_r1_both_negative_returns_positive_area():
    assert triangle_area(-5, -3) == 7.5


def test_r1_negative_zero_height_returns_zero():
    assert triangle_area(5, -0.0) == 0.0


# R1 - entradas invalidas / tipos nao numericos

def test_r1_none_base_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(None, 3)


def test_r1_none_height_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(5, None)


def test_r1_string_base_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area("5", 3)


def test_r1_string_height_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(5, "3")


def test_r1_list_argument_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area([5], 3)


def test_r1_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(5)


def test_r1_no_arguments_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area()


def test_r1_extra_argument_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(5, 3, 1)


# R1 - casos especiais de ponto flutuante

def test_r1_nan_base_returns_nan():
    assert math.isnan(triangle_area(float("nan"), 3))


def test_r1_nan_height_returns_nan():
    assert math.isnan(triangle_area(5, float("nan")))


def test_r1_positive_infinity_base_returns_infinity():
    assert triangle_area(float("inf"), 3) == float("inf")


def test_r1_infinity_times_zero_returns_nan():
    assert math.isnan(triangle_area(float("inf"), 0))


def test_r1_negative_infinity_height_returns_negative_infinity():
    assert triangle_area(5, float("-inf")) == float("-inf")


# R1 - booleanos (subclasses de int em Python)

def test_r1_boolean_true_arguments_behave_as_one():
    assert triangle_area(True, True) == 0.5


def test_r1_boolean_false_argument_returns_zero():
    assert triangle_area(False, 10) == 0.0
