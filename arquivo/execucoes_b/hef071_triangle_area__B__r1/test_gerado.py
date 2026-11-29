"""Testes gerados pela condição B (agente) para hef071_triangle_area."""

import math

import pytest

from alvo import triangle_area


def test_c1_r1():
    # [R1/normal] Triângulo retângulo 3-4-5 é válido; área = 6.00
    assert triangle_area(3, 4, 5) == pytest.approx(6.0)


def test_c2_r1():
    # [R1/invalida] Lados que não formam triângulo (1+2<10) retornam -1
    assert triangle_area(1, 2, 10) == -1


def test_c3_r1():
    # [R1/normal] Triângulo equilátero 2-2-2 é válido; área = sqrt(3) ≈ 1.73 arredondada a 2 casas
    assert triangle_area(2, 2, 2) == pytest.approx(1.73)


def test_c4_r1():
    # [R1/normal] Triângulo isósceles 5-5-6 é válido; área = 12.00
    assert triangle_area(5, 5, 6) == pytest.approx(12.0)


def test_c5_r1():
    # [R1/normal] Ordem dos lados não altera o resultado (5-4-3 equivale a 3-4-5)
    assert triangle_area(5, 4, 3) == pytest.approx(6.0)


def test_c6_r1():
    # [R1/fronteira] Soma de dois lados igual ao terceiro (1+2=3) não forma triângulo válido; retorna -1
    assert triangle_area(1, 2, 3) == -1


def test_c7_r1():
    # [R1/fronteira] Soma de dois lados igual ao terceiro com outra combinação (3+4=7) retorna -1
    assert triangle_area(3, 4, 7) == -1


def test_c8_r1():
    # [R1/fronteira] Logo acima do limite: 2+2>3 forma triângulo válido; área de 2-2-3 = 1.98
    assert triangle_area(2, 2, 3) == pytest.approx(1.98)


def test_c9_r1():
    # [R1/invalida] Um lado nulo não forma triângulo; retorna -1
    assert triangle_area(0, 3, 4) == -1


def test_c10_r1():
    # [R1/invalida] Lado negativo não forma triângulo; retorna -1
    assert triangle_area(-3, 4, 5) == -1


def test_c11_r1():
    # [R1/invalida] Todos os lados nulos não formam triângulo; retorna -1
    assert triangle_area(0, 0, 0) == -1


def test_c12_r1():
    # [R1/normal] Arredondamento a 2 casas decimais: área de 2-3-4 ≈ 2.9047 é retornada como 2.90
    assert triangle_area(2, 3, 4) == pytest.approx(2.9)
