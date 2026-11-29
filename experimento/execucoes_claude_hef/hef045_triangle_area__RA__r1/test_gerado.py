import math

import pytest

from alvo import triangle_area


# R1 — Área de triângulo = a * h / 2.0 (exemplo da docstring)

def test_r1_docstring_example_5_3_returns_7_5():
    assert triangle_area(5, 3) == 7.5


def test_r1_returns_float_type_for_int_inputs():
    result = triangle_area(5, 3)
    assert isinstance(result, float)


def test_r1_formula_base_times_height_over_two():
    assert triangle_area(10, 4) == 20.0


def test_r1_symmetric_in_arguments_for_integers():
    # a * h == h * a para inteiros
    assert triangle_area(3, 8) == triangle_area(8, 3)


def test_r1_result_is_half_of_product():
    a, h = 7, 6
    assert triangle_area(a, h) == (a * h) / 2.0


def test_r1_odd_product_yields_fractional_result():
    assert triangle_area(3, 3) == 4.5


def test_r1_float_inputs():
    assert triangle_area(2.5, 4.0) == 5.0


def test_r1_fractional_inputs_precision():
    assert triangle_area(0.5, 0.5) == 0.125


# R1 — Valores-limite: zero

def test_r1_zero_base_returns_zero():
    assert triangle_area(0, 10) == 0.0


def test_r1_zero_height_returns_zero():
    assert triangle_area(10, 0) == 0.0


def test_r1_both_zero_returns_zero():
    assert triangle_area(0, 0) == 0.0


# R1 — Valores-limite: unidade

def test_r1_unit_inputs_return_half():
    assert triangle_area(1, 1) == 0.5


def test_r1_base_one_height_two():
    assert triangle_area(1, 2) == 1.0


# R1 — Valores negativos (código não os trata; comportamento atual é aritmético)

def test_r1_negative_base_returns_negative_area():
    assert triangle_area(-5, 3) == -7.5


def test_r1_negative_height_returns_negative_area():
    assert triangle_area(5, -3) == -7.5


def test_r1_both_negative_returns_positive_area():
    assert triangle_area(-5, -3) == 7.5


# R1 — Valores grandes e pequenos

def test_r1_large_integers():
    assert triangle_area(1_000_000, 2_000_000) == 1_000_000_000_000.0


def test_r1_very_small_float():
    assert triangle_area(1e-10, 1e-10) == pytest.approx(5e-21)


# R1 — Valores especiais de ponto flutuante

def test_r1_infinity_base_returns_infinity():
    assert triangle_area(math.inf, 2) == math.inf


def test_r1_nan_input_returns_nan():
    assert math.isnan(triangle_area(math.nan, 2))


# R1 — Tipos de entrada inválidos (código não valida; falha em tempo de execução)

def test_r1_string_base_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area("5", 3)


def test_r1_string_height_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(5, "3")


def test_r1_none_base_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(None, 3)


def test_r1_none_height_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(5, None)


def test_r1_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(5)


def test_r1_no_arguments_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area()


def test_r1_too_many_arguments_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(5, 3, 1)


def test_r1_keyword_arguments_work():
    assert triangle_area(a=5, h=3) == 7.5


def test_r1_keyword_arguments_order_independent():
    assert triangle_area(h=3, a=5) == 7.5
