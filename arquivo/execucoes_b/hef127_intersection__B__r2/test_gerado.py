"""Testes gerados pela condição B (agente) para hef127_intersection."""

import math

import pytest

from alvo import intersection


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: intersecção (2,3) tem comprimento 1, não primo, retorna NO
    assert intersection([1, 2], [2, 3]) == 'NO'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: intersecção (0,1) tem comprimento 1, não primo, retorna NO
    assert intersection([-1, 1], [0, 4]) == 'NO'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: intersecção (-3,-1) tem comprimento 2, primo, retorna YES
    assert intersection([-3, -1], [-5, 5]) == 'YES'


def test_c4_r1():
    # [R1/normal] Intersecção (1,3)∩(2,4) = (2,3), comprimento 1, retorna NO conforme o exemplo da docstring
    assert intersection([1, 3], [2, 4]) == 'NO'


def test_c5_r1():
    # [R1/normal] Intersecção (1,4)∩(2,5) = (2,4), comprimento 2, primo, retorna YES
    assert intersection([1, 4], [2, 5]) == 'YES'


def test_c6_r1():
    # [R1/normal] Intersecção (0,5)∩(1,4) = (1,4), comprimento 3, primo, retorna YES
    assert intersection([0, 5], [1, 4]) == 'YES'


def test_c7_r1():
    # [R1/normal] Intersecção (0,4)∩(0,4) = (0,4), comprimento 4, não primo, retorna NO
    assert intersection([0, 4], [0, 4]) == 'NO'


def test_c8_r1():
    # [R1/normal] Intersecção (0,6)∩(1,7) = (1,6), comprimento 5, primo, retorna YES
    assert intersection([0, 6], [1, 7]) == 'YES'


def test_c9_r1():
    # [R1/normal] Intersecção (0,10)∩(2,9) = (2,9), comprimento 7, primo, retorna YES
    assert intersection([0, 10], [2, 9]) == 'YES'


def test_c10_r1():
    # [R1/normal] Intersecção (0,10)∩(3,6) = (3,6), comprimento 3, primo, retorna YES (um intervalo contido no outro)
    assert intersection([0, 10], [3, 6]) == 'YES'


def test_c11_r1():
    # [R1/normal] Intersecção (0,10)∩(1,5) = (1,5), comprimento 4, não primo, retorna NO
    assert intersection([0, 10], [1, 5]) == 'NO'


def test_c12_r1():
    # [R1/normal] Ordem dos intervalos não altera o resultado: (2,5)∩(1,4) = (2,4), comprimento 2, primo, retorna YES
    assert intersection([2, 5], [1, 4]) == 'YES'


def test_c13_r1():
    # [R1/normal] Intersecção de intervalos com extremos negativos: (-10,-2)∩(-7,-1) = (-7,-2), comprimento 5, primo, retorna YES
    assert intersection([-10, -2], [-7, -1]) == 'YES'


def test_c14_r1():
    # [R1/fronteira] Intervalos que se tocam em um único ponto: (1,2)∩(2,3) = (2,2), comprimento 0, não primo, retorna NO (também exemplo da docstring)
    assert intersection([1, 2], [2, 3]) == 'NO'


def test_c15_r1():
    # [R1/fronteira] Intervalo degenerado de um ponto contido em outro: (3,3)∩(1,5) = (3,3), comprimento 0, retorna NO
    assert intersection([3, 3], [1, 5]) == 'NO'


def test_c16_r1():
    # [R1/fronteira] Dois intervalos degenerados idênticos: (4,4)∩(4,4) = (4,4), comprimento 0, retorna NO
    assert intersection([4, 4], [4, 4]) == 'NO'


def test_c17_r1():
    # [R1/fronteira] Intervalos disjuntos (sem intersecção): (1,2)∩(5,6), retorna NO conforme 'se não se intersectam, retornar NO'
    assert intersection([1, 2], [5, 6]) == 'NO'


def test_c18_r1():
    # [R1/fronteira] Intervalos disjuntos com um à esquerda do outro com extremos negativos: (-6,-4)∩(-3,0), retorna NO
    assert intersection([-6, -4], [-3, 0]) == 'NO'


def test_c19_r1():
    # [R1/fronteira] Intervalo degenerado de um ponto fora do outro intervalo: (7,7)∩(1,3), não há intersecção, retorna NO
    assert intersection([7, 7], [1, 3]) == 'NO'


def test_c20_r1():
    # [R1/fronteira] Intersecção de comprimento 2 (menor primo) com extremos que se sobrepõem parcialmente: (0,2)∩(0,5) = (0,2), retorna YES
    assert intersection([0, 2], [0, 5]) == 'YES'


def test_c21_r1():
    # [R1/fronteira] Intersecção de comprimento 1 (não primo, limite inferior dos comprimentos não primos positivos): (0,1)∩(0,1) = (0,1), retorna NO
    assert intersection([0, 1], [0, 1]) == 'NO'


def test_c22_r1():
    # [R1/fronteira] Intersecção de comprimento 0 quando um intervalo começa onde o outro termina com extremos negativos: (-5,-3)∩(-3,-1) = (-3,-3), retorna NO
    assert intersection([-5, -3], [-3, -1]) == 'NO'


def test_c23_r1():
    # [R1/fronteira] Intersecção de comprimento 1 com extremos grandes positivos: (100,101)∩(100,200) = (100,101), retorna NO
    assert intersection([100, 101], [100, 200]) == 'NO'


def test_c24_r1():
    # [R1/fronteira] Intersecção de comprimento 97 (primo grande): (0,97)∩(0,200) = (0,97), retorna YES
    assert intersection([0, 97], [0, 200]) == 'YES'


def test_c25_r1():
    # [R1/fronteira] Intersecção de comprimento 98 (composto, próximo de primo): (0,98)∩(0,200) = (0,98), retorna NO
    assert intersection([0, 98], [0, 200]) == 'NO'
