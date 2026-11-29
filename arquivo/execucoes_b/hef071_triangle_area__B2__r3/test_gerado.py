"""Testes gerados pela condição B2 (agente v2) para hef071_triangle_area."""

import math

import pytest

from alvo import triangle_area


def test_c1_r1():
    # [R1/normal] Triângulo retângulo 3-4-5 é válido; área = 6.00
    assert triangle_area(3, 4, 5) == pytest.approx(6.0)


def test_c2_r1():
    # [R1/normal] Triângulo equilátero 3-3-3 é válido; área arredondada a 2 casas = 3.90
    assert triangle_area(3, 3, 3) == pytest.approx(3.9)


def test_c3_r1():
    # [R1/normal] Triângulo equilátero 2-2-2; área = sqrt(3) ≈ 1.73
    assert triangle_area(2, 2, 2) == pytest.approx(1.73)


def test_c4_r1():
    # [R1/normal] Triângulo isósceles 5-5-6 válido; área = 12.00
    assert triangle_area(5, 5, 6) == pytest.approx(12.0)


def test_c5_r1():
    # [R1/normal] Triângulo escaleno 7-8-9 válido; área = sqrt(12*5*4*3) ≈ 26.83
    assert triangle_area(7, 8, 9) == pytest.approx(26.83)


def test_c6_r1():
    # [R1/normal] Ordem dos lados não altera o resultado (lados em ordem decrescente)
    assert triangle_area(5, 4, 3) == pytest.approx(6.0)


def test_c7_r1():
    # [R1/normal] Ordem dos lados não altera o resultado (ordem intermediária)
    assert triangle_area(4, 5, 3) == pytest.approx(6.0)


def test_c8_r1():
    # [R1/normal] Lados decimais válidos 1.5-2.0-2.5 (retângulo); área = 1.5
    assert triangle_area(1.5, 2.0, 2.5) == pytest.approx(1.5)


def test_c9_r1():
    # [R1/normal] Triângulo com lados grandes 300-400-500; área = 60000.00
    assert triangle_area(300, 400, 500) == pytest.approx(60000.0)


def test_c10_r1():
    # [R1/normal] Arredondamento para 2 casas decimais: 2-3-4 tem área ≈ 2.90
    assert triangle_area(2, 3, 4) == pytest.approx(2.9)


def test_c11_r1():
    # [R1/fronteira] Limite: soma de dois lados igual ao terceiro (1+2=3) NÃO forma triângulo válido; retorna -1
    assert triangle_area(1, 2, 3) == -1


def test_c12_r1():
    # [R1/fronteira] Logo acima do limite: 2+2>3 forma triângulo válido; área ≈ 1.48
    assert triangle_area(2, 2, 3) == pytest.approx(1.48)


def test_c13_r1():
    # [R1/fronteira] Limite: 2+3=5 não é válido; retorna -1
    assert triangle_area(2, 3, 5) == -1


def test_c14_r1():
    # [R1/fronteira] Limite: 1+1=2 degenerado não é válido; retorna -1
    assert triangle_area(1, 1, 2) == -1


def test_c15_r1():
    # [R1/invalida] Exemplo da docstring: lados 1, 2, 10 não formam triângulo; retorna -1
    assert triangle_area(1, 2, 10) == -1


def test_c16_r1():
    # [R1/invalida] Lado muito grande em relação aos outros: 1-1-100 não é triângulo; retorna -1
    assert triangle_area(1, 1, 100) == -1


def test_c17_r1():
    # [R1/invalida] Lado zero não forma triângulo; retorna -1
    assert triangle_area(0, 3, 4) == -1


def test_c18_r1():
    # [R1/invalida] Lado negativo não forma triângulo; retorna -1
    assert triangle_area(-3, 4, 5) == -1


def test_c19_r1():
    # [R1/invalida] Todos os lados negativos; retorna -1
    assert triangle_area(-1, -1, -1) == -1


def test_c20_r1():
    # [R1/invalida] Todos os lados zero; retorna -1
    assert triangle_area(0, 0, 0) == -1


def test_c21_r1():
    # [R1/invalida] Lado muito pequeno com outros grandes: 1-100-100 forma triângulo válido? 1+100>100 sim; área ≈ 49.99
    assert triangle_area(1, 100, 100) == pytest.approx(49.99)


def test_c22_r1():
    # [R1/invalida] Lados 10-10-30: 10+10<30, não é triângulo; retorna -1
    assert triangle_area(10, 10, 30) == -1


def test_c23_r1():
    # [R1/fronteira] Limite com decimais: 0.5+0.5=1.0 degenerado; retorna -1
    assert triangle_area(0.5, 0.5, 1.0) == -1


def test_c24_r1():
    # [R1/normal] Triângulo com lados 6-6-6 (equilátero maior); área ≈ 15.59
    assert triangle_area(6, 6, 6) == pytest.approx(15.59)
