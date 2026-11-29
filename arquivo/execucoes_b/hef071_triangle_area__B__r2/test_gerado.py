"""Testes gerados pela condição B (agente) para hef071_triangle_area."""

import math

import pytest

from alvo import triangle_area


def test_c1_r1():
    # [R1/normal] Triângulo retângulo 3-4-5 é válido; área = 6.00
    assert triangle_area(3, 4, 5) == pytest.approx(6.0)


def test_c2_r1():
    # [R1/invalida] Lados que não formam triângulo (1+2 < 10) retornam -1
    assert triangle_area(1, 2, 10) == -1


def test_c3_r1():
    # [R1/normal] Triângulo equilátero de lado 2; área = sqrt(3) ≈ 1.73
    assert triangle_area(2, 2, 2) == pytest.approx(1.73)


def test_c4_r1():
    # [R1/normal] Arredondamento para 2 casas decimais: triângulo 2-3-4 tem área ≈ 2.9047 e deve retornar 2.90
    assert triangle_area(2, 3, 4) == pytest.approx(2.9)


def test_c5_r1():
    # [R1/fronteira] Soma de dois lados igual ao terceiro (1+2 = 3) não é triângulo válido (desigualdade estrita); retorna -1
    assert triangle_area(1, 2, 3) == -1


def test_c6_r1():
    # [R1/fronteira] Caso logo acima da fronteira: 2+2 > 3 forma triângulo válido (2,2,3); área ≈ 1.98
    assert triangle_area(2, 2, 3) == pytest.approx(1.98)


def test_c7_r1():
    # [R1/fronteira] Lado de comprimento zero com os outros dois iguais: 0+5 = 5 não é estritamente maior, portanto inválido; retorna -1
    assert triangle_area(0, 5, 5) == -1


def test_c8_r1():
    # [R1/invalida] Lados todos iguais a zero: a soma de dois lados (0) não é maior que o terceiro (0); retorna -1
    assert triangle_area(0, 0, 0) == -1


def test_c9_r1():
    # [R1/invalida] Lado negativo não forma triângulo válido segundo a regra de soma; retorna -1
    assert triangle_area(-3, 4, 5) == -1


def test_c10_r1():
    # [R1/normal] Ordem dos lados não altera o resultado: 5-4-3 produz a mesma área 6.00
    assert triangle_area(5, 4, 3) == pytest.approx(6.0)


def test_c11_r1():
    # [R1/normal] Lados decimais válidos: 0.5, 0.5, 0.5 formam triângulo equilátero de área ≈ 0.11
    assert triangle_area(0.5, 0.5, 0.5) == pytest.approx(0.11)
