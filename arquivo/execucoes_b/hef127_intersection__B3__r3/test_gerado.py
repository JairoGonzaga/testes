"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef127_intersection."""

import math

import pytest

from alvo import intersection


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: intersecção (2,3) de comprimento 1, não primo -> NO
    r = intersection((1, 3), (2, 4))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: intervalos apenas encostados (intersecção de comprimento 0) -> NO
    r = intersection((1, 2), (2, 3))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: intersecção (-1,1) de comprimento 2, primo -> YES
    r = intersection((-1, 1), (0, 4))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: intervalos com negativos, intersecção (-3,-1) de comprimento 2 -> YES
    r = intersection((-3, -1), (-5, 5))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c5_r1():
    # [R1/normal] Intervalos disjuntos (sem intersecção) -> NO
    r = intersection((1, 2), (5, 8))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c6_r1():
    # [R1/normal] Intervalos disjuntos com negativos -> NO
    r = intersection((-10, -5), (0, 3))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c7_r1():
    # [R1/normal] Intervalo contido em outro; intersecção = menor intervalo, comprimento 3 (primo) -> YES
    r = intersection((2, 5), (0, 10))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c8_r1():
    # [R1/normal] Intervalos idênticos (1,4): comprimento 3 (primo) -> YES
    r = intersection((1, 4), (1, 4))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c9_r1():
    # [R1/normal] Intersecção de comprimento 4 (não primo) -> NO
    r = intersection((0, 4), (0, 10))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c10_r1():
    # [R1/normal] Intersecção de comprimento 5 (primo) -> YES
    r = intersection((0, 5), (0, 9))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c11_r1():
    # [R1/normal] Intersecção de comprimento 1 (não é primo) -> NO
    r = intersection((0, 3), (2, 6))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c12_r1():
    # [R1/normal] Intersecção de comprimento 7 (primo) -> YES
    r = intersection((0, 7), (-2, 20))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c13_r1():
    # [R1/fronteira] Comprimento 2 (menor primo par, fronteira inferior de primo) -> YES
    r = intersection((0, 2), (-5, 5))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c14_r1():
    # [R1/fronteira] Comprimento 0 (intervalos se tocam só num ponto) -> NO
    r = intersection((0, 5), (5, 9))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c15_r1():
    # [R1/fronteira] Um lado do intervalo degenerado (start == end): intersecção de comprimento 0 -> NO
    r = intersection((3, 3), (0, 10))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c16_r1():
    # [R1/fronteira] Intervalo degenerado (3,3) dentro de outro: intersecção de comprimento 0 -> NO
    r = intersection((3, 3), (3, 3))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c17_r1():
    # [R1/fronteira] Logo abaixo do limite de intersecção: intervalos separados por um inteiro (1,2) e (3,4) -> NO
    r = intersection((1, 2), (3, 4))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c18_r1():
    # [R1/fronteira] Intersecção de comprimento 3 com fronteiras no zero cruzando negativos -> YES
    r = intersection((-2, 1), (-1, 5))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c19_r1():
    # [R1/normal] Ordem dos intervalos invertida deve dar o mesmo resultado (simetria) -> NO
    r = intersection((2, 3), (1, 2))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c20_r1():
    # [R1/normal] Simetria: (0,10) e (2,5) em ordem invertida -> YES (comprimento 3)
    r = intersection((0, 10), (2, 5))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c21_r1():
    # [R1/normal] Intervalos grandes com intersecção de comprimento 11 (primo) -> YES
    r = intersection((-100, 20), (9, 500))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c22_r1():
    # [R1/normal] Intervalos grandes com intersecção de comprimento 9 (não primo) -> NO
    r = intersection((-50, 9), (0, 300))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c23_r1():
    # [R1/normal] Intervalos disjuntos todos negativos -> NO
    r = intersection((-8, -6), (-3, -1))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c24_r1():
    # [R1/invalida] Intervalo com start > end (fora do domínio descrito: start deve ser <= end) — não há regra sobre o resultado, portanto caso apenas para documentar entrada fora do domínio
    r = intersection((5, 1), (0, 10))
    assert type(r).__name__ == 'str'
    assert r == 'NO'
