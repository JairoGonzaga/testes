"""Testes gerados pela condição B (agente) para hef127_intersection."""

import math

import pytest

from alvo import intersection


def test_c1_r1():
    # [R1/normal] Intersecção de (1,2) e (2,3) é o ponto 2, comprimento 0, não primo -> NO
    assert intersection([1, 2], [2, 3]) == 'NO'


def test_c2_r1():
    # [R1/normal] Intersecção de (-1,1) e (0,4) é (0,1), comprimento 1, não primo -> NO
    assert intersection([-1, 1], [0, 4]) == 'NO'


def test_c3_r1():
    # [R1/normal] Intersecção de (-3,-1) e (-5,5) é (-3,-1), comprimento 2, primo -> YES
    assert intersection([-3, -1], [-5, 5]) == 'YES'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: intersecção de (1,3) e (2,4) é (2,3), comprimento 1, não primo -> NO
    assert intersection([1, 3], [2, 4]) == 'NO'


def test_c5_r1():
    # [R1/normal] Intervalos que se intersectam com comprimento 3 (primo): (1,4) e (2,6) -> intersecção (2,4), comprimento 2; use (0,5) e (2,8) -> (2,5), comprimento 3, primo -> YES
    assert intersection([0, 5], [2, 8]) == 'YES'


def test_c6_r1():
    # [R1/normal] Intervalos disjuntos (sem intersecção) -> NO
    assert intersection([1, 2], [5, 6]) == 'NO'


def test_c7_r1():
    # [R1/fronteira] Intervalos disjuntos mas adjacentes sem sobreposição real (1,2) e (3,4) -> NO
    assert intersection([1, 2], [3, 4]) == 'NO'


def test_c8_r1():
    # [R1/fronteira] Intervalos idênticos (2,4) e (2,4): comprimento 2, primo -> YES
    assert intersection([2, 4], [2, 4]) == 'YES'


def test_c9_r1():
    # [R1/fronteira] Intervalos que se tocam em um único ponto (1,3) e (3,5): intersecção (3,3), comprimento 0 -> NO
    assert intersection([1, 3], [3, 5]) == 'NO'


def test_c10_r1():
    # [R1/fronteira] Um intervalo degenerado de um ponto contido em outro: (2,2) e (1,5), intersecção (2,2), comprimento 0 -> NO
    assert intersection([2, 2], [1, 5]) == 'NO'


def test_c11_r1():
    # [R1/fronteira] Comprimento 2 é o menor primo: (0,2) e (0,5) -> intersecção (0,2), comprimento 2 -> YES
    assert intersection([0, 2], [0, 5]) == 'YES'


def test_c12_r1():
    # [R1/normal] Ordem dos intervalos não altera o resultado (simetria)
    assert intersection([-5, 5], [-3, -1]) == 'YES'


def test_c13_r1():
    # [R1/normal] Comprimento 4 (não primo) com intervalos grandes: (0,10) e (3,7) -> intersecção (3,7), comprimento 4 -> NO
    assert intersection([0, 10], [3, 7]) == 'NO'


def test_c14_r1():
    # [R1/normal] Comprimento 7 (primo) com números negativos: (-10,-3) e (-7,0) -> intersecção (-7,-3), comprimento 4 -> NO; use (-10,0) e (-7,5) -> (-7,0), comprimento 7 -> YES
    assert intersection([-10, 0], [-7, 5]) == 'YES'
