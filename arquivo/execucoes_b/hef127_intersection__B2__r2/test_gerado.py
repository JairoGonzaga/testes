"""Testes gerados pela condição B2 (agente v2) para hef127_intersection."""

import math

import pytest

from alvo import intersection


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: intervalos (1,2) e (2,3) intersectam em (2,2), comprimento 0, não primo
    assert intersection([1, 2], [2, 3]) == 'NO'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: (-1,1) e (0,4) intersectam em (0,1), comprimento 1, não primo
    assert intersection([-1, 1], [0, 4]) == 'NO'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: (-3,-1) e (-5,5) intersectam em (-3,-1), comprimento 2, primo
    assert intersection([-3, -1], [-5, 5]) == 'YES'


def test_c4_r1():
    # [R1/normal] Exemplo do enunciado: (1,3) e (2,4) intersectam em (2,3), comprimento 1, não primo
    assert intersection([1, 3], [2, 4]) == 'NO'


def test_c5_r1():
    # [R1/normal] Intersecção (1,4) com comprimento 3, primo
    assert intersection([1, 4], [0, 6]) == 'YES'


def test_c6_r1():
    # [R1/normal] Intersecção (0,5) com comprimento 5, primo
    assert intersection([0, 5], [-2, 8]) == 'YES'


def test_c7_r1():
    # [R1/normal] Intersecção (0,4) com comprimento 4, composto
    assert intersection([0, 4], [-1, 6]) == 'NO'


def test_c8_r1():
    # [R1/normal] Intersecção (0,6) com comprimento 6, composto
    assert intersection([0, 10], [-3, 6]) == 'NO'


def test_c9_r1():
    # [R1/normal] Intersecção (2,9) com comprimento 7, primo
    assert intersection([2, 9], [1, 12]) == 'YES'


def test_c10_r1():
    # [R1/normal] Intervalo idêntico (3,8), comprimento 5, primo
    assert intersection([3, 8], [3, 8]) == 'YES'


def test_c11_r1():
    # [R1/normal] Intervalo idêntico (0,9), comprimento 9, composto
    assert intersection([0, 9], [0, 9]) == 'NO'


def test_c12_r1():
    # [R1/normal] Um intervalo contido no outro: (2,5) dentro de (0,10), comprimento 3, primo
    assert intersection([2, 5], [0, 10]) == 'YES'


def test_c13_r1():
    # [R1/normal] Ordem dos argumentos não altera o resultado (simetria)
    assert intersection([-5, 5], [-3, -1]) == 'YES'


def test_c14_r1():
    # [R1/normal] Intervalos com extremos negativos, intersecção (-7,-2) de comprimento 5, primo
    assert intersection([-10, -2], [-7, -1]) == 'YES'


def test_c15_r1():
    # [R1/normal] Intersecção de comprimento 1 (não primo) entre intervalos com extremos negativos e positivos
    assert intersection([-4, 0], [-1, 3]) == 'NO'


def test_c16_r1():
    # [R1/fronteira] Intervalos que se tocam apenas em um ponto: comprimento 0 (não primo), intervalos fechados
    assert intersection([1, 2], [2, 3]) == 'NO'


def test_c17_r1():
    # [R1/fronteira] Toque em um ponto com valores negativos, comprimento 0
    assert intersection([-5, -3], [-3, 0]) == 'NO'


def test_c18_r1():
    # [R1/fronteira] Comprimento 2 (menor primo par), intersecção (4,6)
    assert intersection([0, 6], [4, 10]) == 'YES'


def test_c19_r1():
    # [R1/fronteira] Comprimento 1 é o primeiro não primo e deve retornar NO, intersecção (0,1)
    assert intersection([0, 1], [0, 5]) == 'NO'


def test_c20_r1():
    # [R1/fronteira] Comprimento 4 (composto logo após o primo 3), intersecção (1,5)
    assert intersection([1, 5], [0, 9]) == 'NO'


def test_c21_r1():
    # [R1/fronteira] Comprimento 3 (primo) em fronteira com 4, intersecção (2,5)
    assert intersection([2, 5], [0, 5]) == 'YES'


def test_c22_r1():
    # [R1/normal] Intervalos grandes, comprimento 97 (primo), intersecção (1000,1097)
    assert intersection([0, 1097], [1000, 2000]) == 'YES'


def test_c23_r1():
    # [R1/normal] Intervalos grandes, comprimento 100 (composto), intersecção (1000,1100)
    assert intersection([0, 1100], [1000, 2000]) == 'NO'


def test_c24_r1():
    # [R1/normal] Intervalos sem intersecção (disjuntos, à esquerda), retorna NO
    assert intersection([1, 2], [5, 9]) == 'NO'


def test_c25_r1():
    # [R1/normal] Intervalos sem intersecção (disjuntos, à direita), retorna NO
    assert intersection([10, 20], [-5, -1]) == 'NO'
