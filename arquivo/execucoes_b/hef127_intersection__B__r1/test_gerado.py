"""Testes gerados pela condição B (agente) para hef127_intersection."""

import math

import pytest

from alvo import intersection


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: intervalos (1,2) e (2,3) se intersectam em (2,2), comprimento 0, que não é primo -> NO
    assert intersection([1, 2], [2, 3]) == 'NO'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: intervalos (-1,1) e (0,4) se intersectam em (0,1), comprimento 1, que não é primo -> NO
    assert intersection([-1, 1], [0, 4]) == 'NO'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: intervalos (-3,-1) e (-5,5) se intersectam em (-3,-1), comprimento 2, que é primo -> YES
    assert intersection([-3, -1], [-5, 5]) == 'YES'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: intervalos (1,3) e (2,4) se intersectam em (2,3), comprimento 1, que não é primo -> NO
    assert intersection([1, 3], [2, 4]) == 'NO'


def test_c5_r1():
    # [R1/normal] Intervalos disjuntos (não se intersectam) -> NO
    assert intersection([1, 2], [3, 4]) == 'NO'


def test_c6_r1():
    # [R1/normal] Intersecção de comprimento 3 (primo): (0,5) e (2,10) -> (2,5), comprimento 3 -> YES
    assert intersection([0, 5], [2, 10]) == 'YES'


def test_c7_r1():
    # [R1/normal] Intersecção de comprimento 4 (não primo): (0,10) e (3,7) -> (3,7), comprimento 4 -> NO
    assert intersection([0, 10], [3, 7]) == 'NO'


def test_c8_r1():
    # [R1/normal] Intersecção de comprimento 5 (primo): (1,6) e (0,20) -> (1,6), comprimento 5 -> YES
    assert intersection([1, 6], [0, 20]) == 'YES'


def test_c9_r1():
    # [R1/normal] Ordem dos intervalos não altera o resultado (simetria): (-5,5) e (-3,-1) -> YES
    assert intersection([-5, 5], [-3, -1]) == 'YES'


def test_c10_r1():
    # [R1/fronteira] Intervalos que se tocam apenas em um ponto (fechados): (1,2) e (2,3) -> intersecção de comprimento 0, não primo -> NO
    assert intersection([1, 2], [2, 3]) == 'NO'


def test_c11_r1():
    # [R1/fronteira] Intervalos disjuntos por uma unidade (1,2) e (3,4) -> NO
    assert intersection([1, 2], [3, 4]) == 'NO'


def test_c12_r1():
    # [R1/fronteira] Intervalo idêntico a si mesmo: (2,4) e (2,4) -> intersecção (2,4), comprimento 2, primo -> YES
    assert intersection([2, 4], [2, 4]) == 'YES'


def test_c13_r1():
    # [R1/fronteira] Intervalo degenerado (ponto) contido em outro: (3,3) e (0,10) -> comprimento 0, não primo -> NO
    assert intersection([3, 3], [0, 10]) == 'NO'


def test_c14_r1():
    # [R1/fronteira] Comprimento 1 não é primo: (0,1) e (1,5) -> intersecção (1,1)? Não: intersecção é (1,1) comprimento 0. Use (0,2) e (1,5) -> (1,2), comprimento 1 -> NO
    assert intersection([0, 2], [1, 5]) == 'NO'


def test_c15_r1():
    # [R1/fronteira] Comprimento 2 é o menor primo: (0,2) e (0,10) -> (0,2), comprimento 2 -> YES
    assert intersection([0, 2], [0, 10]) == 'YES'


def test_c16_r1():
    # [R1/fronteira] Intervalo contido no outro com comprimento primo grande: (10,30) e (0,100) -> comprimento 20, não primo -> NO
    assert intersection([10, 30], [0, 100]) == 'NO'


def test_c17_r1():
    # [R1/fronteira] Comprimento 7 (primo) com números grandes: (1000,1010) e (1003,1020) -> (1003,1010), comprimento 7 -> YES
    assert intersection([1000, 1010], [1003, 1020]) == 'YES'
