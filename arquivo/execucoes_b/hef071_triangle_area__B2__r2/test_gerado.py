"""Testes gerados pela condição B2 (agente v2) para hef071_triangle_area."""

import math

import pytest

from alvo import triangle_area


def test_c1_r1():
    # [R1/normal] Triângulo retângulo 3-4-5 válido; área = 6.00
    assert triangle_area(3, 4, 5) == pytest.approx(6.0)


def test_c2_r1():
    # [R1/normal] Triângulo equilátero 2-2-2 válido; área = sqrt(3) ~ 1.73 arredondado a 2 casas
    assert triangle_area(2, 2, 2) == pytest.approx(1.73)


def test_c3_r1():
    # [R1/normal] Triângulo isósceles 5-5-6 válido; área = 12.00
    assert triangle_area(5, 5, 6) == pytest.approx(12.0)


def test_c4_r1():
    # [R1/normal] Triângulo escaleno 7-8-9 válido; área ~ 26.83 arredondado a 2 casas
    assert triangle_area(7, 8, 9) == pytest.approx(26.83)


def test_c5_r1():
    # [R1/normal] Ordem dos lados não altera o resultado (5-4-3)
    assert triangle_area(5, 4, 3) == pytest.approx(6.0)


def test_c6_r1():
    # [R1/normal] Ordem dos lados não altera o resultado (9-7-8)
    assert triangle_area(9, 7, 8) == pytest.approx(26.83)


def test_c7_r1():
    # [R1/normal] Lados decimais válidos 1.5-2.0-2.5 (retângulo); área = 1.5
    assert triangle_area(1.5, 2.0, 2.5) == pytest.approx(1.5)


def test_c8_r1():
    # [R1/normal] Triângulo grande 300-400-500 válido; área = 60000.00
    assert triangle_area(300, 400, 500) == pytest.approx(60000.0)


def test_c9_r1():
    # [R1/normal] Triângulo com lados pequenos 0.3-0.4-0.5 válido; área = 0.06
    assert triangle_area(0.3, 0.4, 0.5) == pytest.approx(0.06)


def test_c10_r1():
    # [R1/fronteira] Limite: soma de dois lados exatamente igual ao terceiro (1-2-3) não forma triângulo válido -> -1
    assert triangle_area(1, 2, 3) == -1


def test_c11_r1():
    # [R1/fronteira] Limite logo acima: 2-3-4 é válido (2+3 > 4); área = 2.90 arredondado
    assert triangle_area(2, 3, 4) == pytest.approx(2.9)


def test_c12_r1():
    # [R1/fronteira] Limite: lados 2-2-4 (soma de dois = terceiro) -> -1
    assert triangle_area(2, 2, 4) == -1


def test_c13_r1():
    # [R1/fronteira] Limite: 3-3-5 é válido (3+3 > 5); área = 4.47 arredondado
    assert triangle_area(3, 3, 5) == pytest.approx(4.47)


def test_c14_r1():
    # [R1/fronteira] Limite: 5-5-10 (soma de dois = terceiro) -> -1
    assert triangle_area(5, 5, 10) == -1


def test_c15_r1():
    # [R1/invalida] Lados que violam a desigualdade: 1-2-10 -> -1 (exemplo da docstring)
    assert triangle_area(1, 2, 10) == -1


def test_c16_r1():
    # [R1/invalida] Um lado muito maior que os outros: 1-1-5 -> -1
    assert triangle_area(1, 1, 5) == -1


def test_c17_r1():
    # [R1/invalida] Um lado muito maior que os outros em outra posição: 10-2-3 -> -1
    assert triangle_area(10, 2, 3) == -1


def test_c18_r1():
    # [R1/invalida] Lado zero: 0-3-3 não forma triângulo válido -> -1
    assert triangle_area(0, 3, 3) == -1


def test_c19_r1():
    # [R1/invalida] Lado negativo: -3-4-5 não forma triângulo válido -> -1
    assert triangle_area(-3, 4, 5) == -1


def test_c20_r1():
    # [R1/invalida] Todos os lados negativos: -1-(-1)-(-1) -> -1
    assert triangle_area(-1, -1, -1) == -1


def test_c21_r1():
    # [R1/invalida] Todos os lados zero: 0-0-0 -> -1
    assert triangle_area(0, 0, 0) == -1


def test_c22_r1():
    # [R1/invalida] Lados 1-1-3 com soma de dois menor que o terceiro -> -1
    assert triangle_area(1, 1, 3) == -1
