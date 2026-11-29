"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef133_sum_squares."""

import math

import pytest

from alvo import sum_squares


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista de inteiros positivos sem arredondamento necessário
    r = sum_squares([1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 14


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: quadrados de inteiros maiores
    r = sum_squares([1, 4, 9])
    assert type(r).__name__ == 'int'
    assert r == 98


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: lista com quatro inteiros ímpares
    r = sum_squares([1, 3, 5, 7])
    assert type(r).__name__ == 'int'
    assert r == 84


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: floats positivos e zero, arredondados para cima antes de elevar ao quadrado
    r = sum_squares([1.4, 4.2, 0])
    assert type(r).__name__ == 'int'
    assert r == 29


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: float negativo com arredondamento para cima (teto) em direção a zero
    r = sum_squares([-2.4, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c6_r1():
    # [R1/normal] Lista com um único elemento inteiro
    r = sum_squares([5])
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c7_r1():
    # [R1/normal] Lista com um único float que deve ser arredondado para cima
    r = sum_squares([1.1])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c8_r1():
    # [R1/normal] Lista com apenas zeros inteiros
    r = sum_squares([0, 0, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/normal] Lista com apenas números negativos inteiros
    r = sum_squares([-1, -2, -3])
    assert type(r).__name__ == 'int'
    assert r == 14


def test_c10_r1():
    # [R1/normal] Mistura de negativos e positivos inteiros
    r = sum_squares([-1, 2, -3, 4])
    assert type(r).__name__ == 'int'
    assert r == 30


def test_c11_r1():
    # [R1/fronteira] Float exatamente inteiro (sem necessidade de arredondamento) entre inteiros
    r = sum_squares([2.0, 3.0])
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c12_r1():
    # [R1/fronteira] Float muito pequeno positivo que deve virar 1 pelo teto
    r = sum_squares([0.001])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] Float muito pequeno negativo: teto leva a zero (lado negativo do limite)
    r = sum_squares([-0.001])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] Valor -0.5 com teto igual a zero (fronteira de arredondamento negativo)
    r = sum_squares([-0.5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/fronteira] Valor 0.5 com teto igual a 1 (fronteira de arredondamento positivo)
    r = sum_squares([0.5])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/fronteira] Lista vazia: soma de nenhum quadrado
    r = sum_squares([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/fronteira] Lista com um único zero
    r = sum_squares([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/fronteira] Floats negativos que o teto aproxima de zero e de -1
    r = sum_squares([-1.0, -1.5])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c19_r1():
    # [R1/normal] Lista com floats mistos positivos e negativos
    r = sum_squares([2.3, -2.7, 3.9])
    assert type(r).__name__ == 'int'
    assert r == 29


def test_c20_r1():
    # [R1/normal] Lista maior com inteiros pequenos repetidos
    r = sum_squares([1, 1, 1, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 5
