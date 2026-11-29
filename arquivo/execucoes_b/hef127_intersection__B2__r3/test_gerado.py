"""Testes gerados pela condição B2 (agente v2) para hef127_intersection."""

import math

import pytest

from alvo import intersection


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: intervalos (1,2) e (2,3) intersectam em (2,2), comprimento 0, não é primo -> NO
    assert intersection([1, 2], [2, 3]) == 'NO'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: (-1,1) e (0,4) intersectam em (0,1), comprimento 1, não é primo -> NO
    assert intersection([-1, 1], [0, 4]) == 'NO'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: (-3,-1) e (-5,5) intersectam em (-3,-1), comprimento 2, primo -> YES
    assert intersection([-3, -1], [-5, 5]) == 'YES'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: (1,3) e (2,4) intersectam em (2,3), comprimento 1, não é primo -> NO
    assert intersection([1, 3], [2, 4]) == 'NO'


def test_c5_r1():
    # [R1/normal] Intersecção (1,4) com comprimento 3, primo -> YES
    assert intersection([0, 4], [1, 6]) == 'YES'


def test_c6_r1():
    # [R1/normal] Intersecção (0,5) com comprimento 5, primo -> YES
    assert intersection([0, 5], [-2, 7]) == 'YES'


def test_c7_r1():
    # [R1/normal] Intersecção (0,4) com comprimento 4, não primo -> NO
    assert intersection([0, 4], [-1, 10]) == 'NO'


def test_c8_r1():
    # [R1/normal] Intersecção (0,6) com comprimento 6, não primo -> NO
    assert intersection([0, 10], [2, 6]) == 'NO'


def test_c9_r1():
    # [R1/normal] Intersecção (0,7) com comprimento 7, primo -> YES
    assert intersection([-5, 7], [0, 20]) == 'YES'


def test_c10_r1():
    # [R1/normal] Intersecção (10,12) com comprimento 2, primo -> YES
    assert intersection([10, 12], [9, 15]) == 'YES'


def test_c11_r1():
    # [R1/normal] Intervalos idênticos (3,8): comprimento 5, primo -> YES
    assert intersection([3, 8], [3, 8]) == 'YES'


def test_c12_r1():
    # [R1/normal] Intervalo contido em outro: (2,4) dentro de (0,10), comprimento 2, primo -> YES
    assert intersection([0, 10], [2, 4]) == 'YES'


def test_c13_r1():
    # [R1/normal] Intervalos de comprimento zero idênticos (5,5): comprimento 0, não primo -> NO
    assert intersection([5, 5], [5, 5]) == 'NO'


def test_c14_r1():
    # [R1/normal] Intervalos disjuntos (1,2) e (5,6) -> NO
    assert intersection([1, 2], [5, 6]) == 'NO'


def test_c15_r1():
    # [R1/normal] Intervalos disjuntos com negativos (-10,-5) e (-3,0) -> NO
    assert intersection([-10, -5], [-3, 0]) == 'NO'


def test_c16_r1():
    # [R1/fronteira] Intervalos que se tocam só no ponto (1,2) e (2,3): intersecção de comprimento 0 -> NO (fronteira fechada, existe intersecção mas comprimento 0)
    assert intersection([1, 2], [2, 3]) == 'NO'


def test_c17_r1():
    # [R1/fronteira] Intervalos adjacentes sem sobreposição (1,2) e (3,4): não intersectam -> NO
    assert intersection([1, 2], [3, 4]) == 'NO'


def test_c18_r1():
    # [R1/fronteira] Comprimento 2 (menor primo) na fronteira: (0,2) e (0,5) -> YES
    assert intersection([0, 2], [0, 5]) == 'YES'


def test_c19_r1():
    # [R1/fronteira] Comprimento 1 (menor não primo positivo) na fronteira: (0,1) e (0,5) -> NO
    assert intersection([0, 1], [0, 5]) == 'NO'


def test_c20_r1():
    # [R1/fronteira] Comprimento 3 logo acima de 2: (0,3) e (0,3) -> YES
    assert intersection([0, 3], [0, 3]) == 'YES'


def test_c21_r1():
    # [R1/fronteira] Comprimento 4 logo acima de 3, não primo: (0,4) e (-2,4) -> NO
    assert intersection([0, 4], [-2, 4]) == 'NO'


def test_c22_r1():
    # [R1/fronteira] Intervalo degenerado (4,4) intersectando (0,10): comprimento 0 -> NO
    assert intersection([4, 4], [0, 10]) == 'NO'


def test_c23_r1():
    # [R1/fronteira] Intervalo degenerado (3,3) intersectando (0,10): comprimento 0 -> NO
    assert intersection([0, 10], [3, 3]) == 'NO'


def test_c24_r1():
    # [R1/fronteira] Intervalo degenerado (7,7) fora de (0,5): não intersecta -> NO
    assert intersection([7, 7], [0, 5]) == 'NO'
