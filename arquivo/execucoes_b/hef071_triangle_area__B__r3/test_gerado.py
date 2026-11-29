"""Testes gerados pela condição B (agente) para hef071_triangle_area."""

import math

import pytest

from alvo import triangle_area


def test_c1_r1():
    # [R1/normal] Triângulo retângulo 3-4-5 é válido e a área é 6.00
    assert triangle_area(3, 4, 5) == pytest.approx(6.0)


def test_c2_r1():
    # [R1/invalida] Lados que não formam triângulo (1+2<10) devem retornar -1
    assert triangle_area(1, 2, 10) == -1


def test_c3_r1():
    # [R1/normal] Triângulo equilátero 2-2-2 tem área arredondada a 2 casas: sqrt(3) ≈ 1.73
    assert triangle_area(2, 2, 2) == pytest.approx(1.73)


def test_c4_r1():
    # [R1/normal] Ordem dos lados não deve alterar o resultado (permutação de 3-4-5)
    assert triangle_area(5, 3, 4) == pytest.approx(6.0)


def test_c5_r1():
    # [R1/fronteira] Soma de dois lados igual ao terceiro (1+2=3) não forma triângulo válido (desigualdade estrita) — retorna -1
    assert triangle_area(1, 2, 3) == -1


def test_c6_r1():
    # [R1/fronteira] Logo acima do limite: 2+2>3 forma triângulo válido; área de 2-2-3 é ~1.98
    assert triangle_area(2, 2, 3) == pytest.approx(1.98)


def test_c7_r1():
    # [R1/invalida] Lado zero não forma triângulo; soma dos outros dois (1+2) não supera o zero... caso degenerado: 0+1 não > 2, retorna -1
    assert triangle_area(0, 1, 2) == -1


def test_c8_r1():
    # [R1/invalida] Lado negativo não forma triângulo válido e deve retornar -1
    assert triangle_area(-3, 4, 5) == -1


def test_c9_r1():
    # [R1/invalida] Todos os lados iguais a zero não formam triângulo; retorna -1
    assert triangle_area(0, 0, 0) == -1


def test_c10_r1():
    # [R1/normal] Arredondamento a 2 casas decimais com lados decimais: 1.5-2.5-3.0 deve arredondar a área
    assert triangle_area(1.5, 2.5, 3.0) == pytest.approx(1.61)
