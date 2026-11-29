import pytest
from alvo import triangle_area


# R1: área = a * h / 2.0 (exemplo da docstring)

def test_r1_docstring_example_returns_7_5():
    assert triangle_area(5, 3) == 7.5


def test_r1_returns_float_type_for_int_inputs():
    result = triangle_area(5, 3)
    assert isinstance(result, float)


def test_r1_formula_base_times_height_over_two():
    assert triangle_area(10, 4) == 20.0


def test_r1_result_is_half_of_product():
    assert triangle_area(7, 6) == (7 * 6) / 2.0


def test_r1_commutative_in_arguments():
    # a * h == h * a, portanto o resultado não depende da ordem
    assert triangle_area(3, 8) == triangle_area(8, 3)


def test_r1_integer_inputs_with_odd_product_return_fraction():
    assert triangle_area(3, 3) == 4.5


def test_r1_float_inputs():
    assert triangle_area(2.5, 4.0) == 5.0


def test_r1_fractional_result():
    assert triangle_area(1.5, 1.0) == 0.75


# R1: valores-limite e casos especiais

def test_r1_zero_base_returns_zero():
    assert triangle_area(0, 10) == 0.0


def test_r1_zero_height_returns_zero():
    assert triangle_area(10, 0) == 0.0


def test_r1_both_zero_returns_zero():
    assert triangle_area(0, 0) == 0.0


def test_r1_unit_values():
    assert triangle_area(1, 1) == 0.5


def test_r1_negative_base_returns_negative_area():
    # Sem validação no código atual: entrada negativa produz resultado negativo
    assert triangle_area(-5, 3) == -7.5


def test_r1_negative_height_returns_negative_area():
    assert triangle_area(5, -3) == -7.5


def test_r1_both_negative_returns_positive_area():
    assert triangle_area(-5, -3) == 7.5


def test_r1_large_values():
    assert triangle_area(1_000_000, 2_000_000) == 1_000_000_000_000.0


def test_r1_very_small_float_values():
    assert triangle_area(1e-10, 1e-10) == pytest.approx(5e-21)


# R1: entradas inválidas (comportamento atual do código)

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


def test_r1_too_many_arguments_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(5, 3, 1)


def test_r1_keyword_arguments_match_positional():
    assert triangle_area(a=5, h=3) == 7.5
