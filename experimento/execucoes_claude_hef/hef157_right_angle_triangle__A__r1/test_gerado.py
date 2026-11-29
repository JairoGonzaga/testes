import pytest
from alvo import right_angle_triangle


# R1 — Retorna True quando os três lados formam um triângulo retângulo
def test_r1_pythagorean_triple_3_4_5_returns_true():
    assert right_angle_triangle(3, 4, 5) is True


def test_r1_pythagorean_triple_5_12_13_returns_true():
    assert right_angle_triangle(5, 12, 13) is True


def test_r1_hypotenuse_in_first_position_returns_true():
    # A ordem dos lados não deve importar: a hipotenusa pode vir em qualquer posição
    assert right_angle_triangle(5, 3, 4) is True


def test_r1_hypotenuse_in_middle_position_returns_true():
    assert right_angle_triangle(3, 5, 4) is True


def test_r1_right_isosceles_triangle_returns_true():
    # Triângulo retângulo isósceles: catetos iguais, hipotenusa = cateto * sqrt(2)
    assert right_angle_triangle(1, 1, 2 ** 0.5) is True


# R1 — Retorna False quando os lados não formam triângulo retângulo
def test_r1_example_1_2_3_returns_false():
    assert right_angle_triangle(1, 2, 3) is False


def test_r1_equilateral_triangle_returns_false():
    assert right_angle_triangle(2, 2, 2) is False


def test_r1_acute_triangle_returns_false():
    # Todos os ângulos agudos: 4² + 4² > 5²
    assert right_angle_triangle(4, 4, 5) is False


def test_r1_obtuse_triangle_returns_false():
    # Um ângulo obtuso: 2² + 3² < 4²
    assert right_angle_triangle(2, 3, 4) is False


# R1 — Fronteira: a verificação é exata, não aproximada
def test_r1_boundary_just_above_pythagorean_returns_false():
    # 3² + 4² = 25, 5.0001² > 25: não é retângulo
    assert right_angle_triangle(3, 4, 5.0001) is False


def test_r1_boundary_just_below_pythagorean_returns_false():
    assert right_angle_triangle(3, 4, 4.9999) is False


# R1 — Fronteira: lados que não formam triângulo (desigualdade triangular)
def test_r1_degenerate_triangle_zero_side_returns_false():
    # Um lado zero não define um triângulo; o par 3, 4 não forma ângulo reto com 0
    assert right_angle_triangle(0, 3, 4) is False


def test_r1_degenerate_collinear_sides_returns_false():
    # Lados colineares (1 + 2 = 3): não é um triângulo, não há ângulo reto
    assert right_angle_triangle(1, 2, 3) is False


# R1 — Entradas de ponto flutuante representando o triângulo retângulo
def test_r1_float_pythagorean_triple_returns_true():
    assert right_angle_triangle(0.6, 0.8, 1.0) is True


# R1 — Ordem arbitrária com lados repetidos
def test_r1_permutation_invariance_returns_same_result():
    assert right_angle_triangle(4, 5, 3) == right_angle_triangle(3, 4, 5)
    assert right_angle_triangle(5, 4, 3) == right_angle_triangle(3, 4, 5)
