import pytest
from alvo import right_angle_triangle


# R1 — Retorna True se os três lados formam um triângulo retângulo, False caso contrário.

def test_r1_pythagorean_triple_3_4_5_returns_true():
    assert right_angle_triangle(3, 4, 5) is True


def test_r1_non_right_triangle_1_2_3_returns_false():
    assert right_angle_triangle(1, 2, 3) is False


def test_r1_right_triangle_independent_of_side_order_returns_true():
    # Ordem dos lados não deve importar: a hipotenusa pode estar em qualquer posição.
    assert right_angle_triangle(5, 3, 4) is True
    assert right_angle_triangle(4, 5, 3) is True


def test_r1_hypotenuse_first_argument_returns_true():
    assert right_angle_triangle(5, 4, 3) is True


def test_r1_equilateral_triangle_returns_false():
    # Triângulo equilátero (3, 3, 3): nenhum ângulo de 90°.
    assert right_angle_triangle(3, 3, 3) is False


def test_r1_isosceles_non_right_triangle_returns_false():
    assert right_angle_triangle(2, 2, 3) is False


def test_r1_other_pythagorean_triple_5_12_13_returns_true():
    assert right_angle_triangle(5, 12, 13) is True


def test_r1_scaled_pythagorean_triple_6_8_10_returns_true():
    assert right_angle_triangle(6, 8, 10) is True


def test_r1_almost_pythagorean_returns_false():
    # Próximo de 3-4-5, porém não satisfaz a relação de Pitágoras.
    assert right_angle_triangle(3, 4, 6) is False


def test_r1_result_is_boolean_type():
    assert isinstance(right_angle_triangle(3, 4, 5), bool)
    assert isinstance(right_angle_triangle(1, 2, 3), bool)
