"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef047_median."""

import math

import pytest

from alvo import median


def test_c1_r1():
    # [R1/normal] lista ímpar desordenada, mediana é o elemento central após ordenar
    r = median([3, 1, 2, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c2_r1():
    # [R1/normal] lista par com negativos e valor grande, média dos dois centrais
    r = median([-10, 4, 6, 1000, 10, 20])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(8.0, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/fronteira] lista com um único elemento, mediana é o próprio elemento
    r = median([7])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c4_r1():
    # [R1/fronteira] lista com dois elementos, mediana é a média dos dois
    r = median([1, 2])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.5, rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/fronteira] lista com três elementos, mediana é o central
    r = median([9, 1, 5])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c6_r1():
    # [R1/fronteira] lista com quatro elementos, média dos dois centrais
    r = median([1, 2, 3, 4])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.5, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] lista já ordenada de tamanho ímpar
    r = median([1, 2, 3, 4, 5, 6, 7])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c8_r1():
    # [R1/normal] lista ordenada decrescente de tamanho par
    r = median([8, 6, 4, 2])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(5.0, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] todos os elementos iguais
    r = median([5, 5, 5, 5])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(5.0, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] somente negativos, tamanho ímpar
    r = median([-3, -1, -2])
    assert type(r).__name__ == 'int'
    assert r == -2


def test_c11_r1():
    # [R1/normal] somente negativos, tamanho par
    r = median([-4, -8, -2, -6])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-5.0, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/normal] valores de mistura com zero, tamanho ímpar
    r = median([0, 3, -3, 1, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/normal] elementos repetidos, tamanho par
    r = median([2, 2, 3, 3])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.5, rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/normal] elementos de ponto flutuante, tamanho ímpar
    r = median([1.5, 0.5, 2.5])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.5, rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/normal] elementos de ponto flutuante, tamanho par
    r = median([0.5, 1.5, 2.5, 3.5])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.0, rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/normal] mistura de inteiros e flutuantes
    r = median([1, 2.5, 4])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.5, rel=1e-06, abs=1e-06)


def test_c17_r1():
    # [R1/normal] lista ímpar com maior elemento no início
    r = median([100, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c18_r1():
    # [R1/normal] lista com menor elemento no final, tamanho par
    r = median([5, 6, 7, 0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(5.5, rel=1e-06, abs=1e-06)


def test_c19_r1():
    # [R1/normal] lista ímpar contendo valores grandes e pequenos
    r = median([1000, -1000, 0])
    assert type(r).__name__ == 'int'
    assert r == 0
