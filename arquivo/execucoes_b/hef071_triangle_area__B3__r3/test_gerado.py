"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef071_triangle_area."""

import math

import pytest

from alvo import triangle_area


def test_c1_r1():
    # [R1/normal] Triângulo retângulo 3-4-5, área 6.00 (exemplo da docstring)
    r = triangle_area(3, 4, 5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(6.0, rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Triângulo equilátero de lado 2
    r = triangle_area(2, 2, 2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.73, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Triângulo isósceles válido 5-5-6
    r = triangle_area(5, 5, 6)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(12.0, rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Triângulo escaleno válido 4-5-6
    r = triangle_area(4, 5, 6)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(9.92, rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Lados em ordem não crescente (independência da ordem) 5-4-3
    r = triangle_area(5, 4, 3)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(6.0, rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Lados em ordem intermediária 4-3-5
    r = triangle_area(4, 3, 5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(6.0, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Triângulo com lados não inteiros 1.5-1.5-1.5
    r = triangle_area(1.5, 1.5, 1.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.97, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Triângulo com área que exige arredondamento 2-3-4
    r = triangle_area(2, 3, 4)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.9, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Triângulo com área que exige arredondamento 3-3-5
    r = triangle_area(3, 3, 5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.15, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Triângulo retângulo 6-8-10
    r = triangle_area(6, 8, 10)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(24.0, rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/fronteira] Soma de dois lados exatamente um pouco acima do terceiro (válido, quase degenerado) 1-1-1.99
    r = triangle_area(1, 1, 1.99)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.1, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/fronteira] Soma de dois lados igual ao terceiro: degenerado, não é triângulo válido 1-2-3
    r = triangle_area(1, 2, 3)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c13_r1():
    # [R1/fronteira] Soma de dois lados igual ao terceiro, lados maiores 2-3-5
    r = triangle_area(2, 3, 5)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c14_r1():
    # [R1/fronteira] Soma de dois lados logo abaixo do terceiro 2-3-5.01
    r = triangle_area(2, 3, 5.01)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c15_r1():
    # [R1/invalida] Um lado muito maior que a soma dos outros dois (exemplo da docstring) 1-2-10
    r = triangle_area(1, 2, 10)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c16_r1():
    # [R1/invalida] Lados que não formam triângulo 1-1-3
    r = triangle_area(1, 1, 3)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c17_r1():
    # [R1/invalida] Lado grande com dois lados pequenos 10-1-2
    r = triangle_area(10, 1, 2)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c18_r1():
    # [R1/invalida] Lados com um cateto 1 e hipotenusa 5 sem formar triângulo 1-1-5
    r = triangle_area(1, 1, 5)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c19_r1():
    # [R1/invalida] Um lado zero (comprimento nulo) 0-3-3
    r = triangle_area(0, 3, 3)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c20_r1():
    # [R1/invalida] Lado negativo -1-2-2
    r = triangle_area(-1, 2, 2)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c21_r1():
    # [R1/invalida] Todos os lados zero 0-0-0
    r = triangle_area(0, 0, 0)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c22_r1():
    # [R1/invalida] Lados negativos todos -3-4-5
    r = triangle_area(-3, -4, -5)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c23_r1():
    # [R1/fronteira] Triângulo com lados pequenos e válidos 0.5-0.5-0.5
    r = triangle_area(0.5, 0.5, 0.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.11, rel=1e-06, abs=1e-06)


def test_c24_r1():
    # [R1/normal] Triângulo com lados grandes 30-40-50
    r = triangle_area(30, 40, 50)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(600.0, rel=1e-06, abs=1e-06)


def test_c25_r1():
    # [R1/invalida] Soma de dois lados muito menor que o terceiro 2-2-7
    r = triangle_area(2, 2, 7)
    assert type(r).__name__ == 'int'
    assert r == -1
