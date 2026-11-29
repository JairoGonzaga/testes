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
    assert intersection([0, 6], [-1, 4]) == 'NO'


def test_c8_r1():
    # [R1/normal] Intersecção (0,6) com comprimento 6, não primo -> NO
    assert intersection([0, 10], [-5, 6]) == 'NO'


def test_c9_r1():
    # [R1/normal] Intersecção (2,4) com comprimento 2, primo -> YES
    assert intersection([-10, 4], [2, 9]) == 'YES'


def test_c10_r1():
    # [R1/normal] Intersecção (10,17) com comprimento 7, primo -> YES
    assert intersection([5, 17], [10, 30]) == 'YES'


def test_c11_r1():
    # [R1/normal] Intersecção (3,12) com comprimento 9, não primo -> NO
    assert intersection([3, 12], [0, 20]) == 'NO'


def test_c12_r1():
    # [R1/normal] Um intervalo contido no outro: (2,4) em (0,10), comprimento 2, primo -> YES
    assert intersection([0, 10], [2, 4]) == 'YES'


def test_c13_r1():
    # [R1/normal] Intervalos idênticos (1,4), comprimento 3, primo -> YES
    assert intersection([1, 4], [1, 4]) == 'YES'


def test_c14_r1():
    # [R1/normal] Intervalos degenerados idênticos (5,5), comprimento 0, não primo -> NO
    assert intersection([5, 5], [5, 5]) == 'NO'


def test_c15_r1():
    # [R1/normal] Intersecção com ponto único em comum (0,0) quando um termina e outro começa em 0 -> NO
    assert intersection([-3, 0], [0, 3]) == 'NO'


def test_c16_r1():
    # [R1/normal] Intervalos de extremos negativos com intersecção de comprimento 2 -> YES
    assert intersection([-8, -2], [-4, 0]) == 'YES'


def test_c17_r1():
    # [R1/normal] Intervalos grandes com intersecção de comprimento 1 -> NO
    assert intersection([1000, 2000], [1999, 3000]) == 'NO'


def test_c18_r1():
    # [R1/normal] Intervalos grandes com intersecção de comprimento 997 (primo) -> YES
    assert intersection([1000, 2000], [1003, 3000]) == 'YES'


def test_c19_r1():
    # [R1/fronteira] Comprimento 1 da intersecção (menor valor positivo não primo) -> NO
    assert intersection([0, 1], [1, 2]) == 'NO'


def test_c20_r1():
    # [R1/fronteira] Comprimento 2 (menor primo) -> YES
    assert intersection([0, 2], [0, 5]) == 'YES'


def test_c21_r1():
    # [R1/fronteira] Comprimento 3 de um lado do limite (primo) -> YES
    assert intersection([0, 3], [0, 3]) == 'YES'


def test_c22_r1():
    # [R1/fronteira] Comprimento 4 do outro lado do limite (não primo) -> NO
    assert intersection([0, 4], [-1, 9]) == 'NO'


def test_c23_r1():
    # [R1/fronteira] Intersecção com comprimento 0 (apenas ponto em comum à direita) -> NO
    assert intersection([0, 2], [2, 5]) == 'NO'


def test_c24_r1():
    # [R1/fronteira] Intersecção com comprimento 0 (apenas ponto em comum à esquerda) -> NO
    assert intersection([2, 5], [0, 2]) == 'NO'


def test_c25_r1():
    # [R1/fronteira] Intersecção com comprimento 1 em intervalos de inteiros negativos (menos que o limite) -> NO
    assert intersection([-5, -3], [-4, -1]) == 'NO'


def test_c26_r1():
    # [R1/invalida] Intervalos que não se intersectam (disjuntos à direita) -> NO
    assert intersection([0, 2], [5, 9]) == 'NO'


def test_c27_r1():
    # [R1/invalida] Intervalos que não se intersectam (disjuntos à esquerda) -> NO
    assert intersection([5, 9], [0, 2]) == 'NO'


def test_c28_r1():
    # [R1/invalida] Intervalos disjuntos com valores negativos -> NO
    assert intersection([-10, -6], [-5, 0]) == 'NO'
