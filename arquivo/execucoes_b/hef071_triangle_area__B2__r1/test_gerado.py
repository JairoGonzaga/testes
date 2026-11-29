"""Testes gerados pela condição B2 (agente v2) para hef071_triangle_area."""

import math

import pytest

from alvo import triangle_area


def test_c1_r1():
    # [R1/normal] Triângulo retângulo 3-4-5 é válido e a área é 6.00
    assert triangle_area(3, 4, 5) == pytest.approx(6.0)


def test_c2_r1():
    # [R1/normal] Triângulo equilátero de lado 2 é válido; área = sqrt(3) ≈ 1.73 arredondada para 2 casas
    assert triangle_area(2, 2, 2) == pytest.approx(1.73)


def test_c3_r1():
    # [R1/normal] Triângulo equilátero de lado 10; área = 25*sqrt(3) ≈ 43.30
    assert triangle_area(10, 10, 10) == pytest.approx(43.3)


def test_c4_r1():
    # [R1/normal] Triângulo isósceles 5-5-6 válido; área = 12.00 (base 6, altura 4)
    assert triangle_area(5, 5, 6) == pytest.approx(12.0)


def test_c5_r1():
    # [R1/normal] Ordem dos lados não altera a área (permutação 5-4-3)
    assert triangle_area(5, 4, 3) == pytest.approx(6.0)


def test_c6_r1():
    # [R1/normal] Ordem dos lados não altera a área (permutação 4-5-3)
    assert triangle_area(4, 5, 3) == pytest.approx(6.0)


def test_c7_r1():
    # [R1/normal] Triângulo escaleno 7-8-9 válido; área = 26.83 (Heron: s=12, sqrt(12*5*4*3)=sqrt(720)≈26.83)
    assert triangle_area(7, 8, 9) == pytest.approx(26.83)


def test_c8_r1():
    # [R1/normal] Lados decimais válidos 0.5, 0.5, 0.5; área = sqrt(3)/16 ≈ 0.11
    assert triangle_area(0.5, 0.5, 0.5) == pytest.approx(0.11)


def test_c9_r1():
    # [R1/normal] Triângulo 6-8-10 (múltiplo de 3-4-5) válido; área = 24.00
    assert triangle_area(6, 8, 10) == pytest.approx(24.0)


def test_c10_r1():
    # [R1/normal] Triângulo 13-14-15 válido; área = 84.00 (Heron)
    assert triangle_area(13, 14, 15) == pytest.approx(84.0)


def test_c11_r1():
    # [R1/normal] Triângulo 2-3-4 válido; área = 2.90 (Heron: s=4.5, sqrt(4.5*2.5*1.5*0.5)≈2.90)
    assert triangle_area(2, 3, 4) == pytest.approx(2.9)


def test_c12_r1():
    # [R1/fronteira] Soma de dois lados igual ao terceiro (1+2=3) não forma triângulo válido: retorna -1
    assert triangle_area(1, 2, 3) == -1


def test_c13_r1():
    # [R1/fronteira] Logo acima do limite: 1+2 > 2.999 forma triângulo válido? Caso 2.5, 2.5, 5 (soma = 5, limite) retorna -1
    assert triangle_area(2.5, 2.5, 5) == -1


def test_c14_r1():
    # [R1/fronteira] Logo acima do limite de degeneração: 2.5+2.5 > 4.99 com lado 4.99 é válido; área ≈ 1.25
    assert triangle_area(2.5, 2.5, 4.99) == pytest.approx(1.25)


def test_c15_r1():
    # [R1/invalida] Triângulo inválido 1-2-10 do exemplo da especificação retorna -1
    assert triangle_area(1, 2, 10) == -1


def test_c16_r1():
    # [R1/invalida] Lado muito maior que a soma dos outros dois retorna -1
    assert triangle_area(1, 1, 5) == -1


def test_c17_r1():
    # [R1/invalida] Um dos lados maior que a soma dos outros (ordem diferente) retorna -1
    assert triangle_area(10, 1, 2) == -1


def test_c18_r1():
    # [R1/invalida] Lado 1 e lados 1, 1: 1+1=2 não é maior que... soma 1+1 = 2 > 2? Caso 1,1,2 (limite) retorna -1
    assert triangle_area(1, 1, 2) == -1


def test_c19_r1():
    # [R1/invalida] Lados 3, 3, 6 (degenerado: soma = terceiro lado) retorna -1
    assert triangle_area(3, 3, 6) == -1


def test_c20_r1():
    # [R1/invalida] Lados 1, 5, 2 (lado 5 excede soma 1+2) retorna -1
    assert triangle_area(1, 5, 2) == -1


def test_c21_r1():
    # [R1/invalida] Lado zero: 0+3 > 4? Caso 0,3,3 não satisfaz 0+3>3 (limite) retorna -1
    assert triangle_area(0, 3, 3) == -1


def test_c22_r1():
    # [R1/invalida] Lados negativos não formam triângulo válido retorna -1
    assert triangle_area(-3, 4, 5) == -1


def test_c23_r1():
    # [R1/invalida] Todos os lados negativos retorna -1
    assert triangle_area(-1, -1, -1) == -1
