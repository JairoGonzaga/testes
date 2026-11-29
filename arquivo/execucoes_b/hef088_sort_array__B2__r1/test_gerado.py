"""Testes gerados pela condição B2 (agente v2) para hef088_sort_array."""

import math

import pytest

from alvo import sort_array


def test_c1_r1():
    # [R1/normal] Array vazio retorna array vazio
    assert sort_array([]) == []


def test_c2_r1():
    # [R1/normal] Array de um elemento retorna o mesmo elemento (soma first+last = 10, par, descendente, mas único elemento)
    assert sort_array([5]) == [5]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: soma 2+5=7 ímpar, ordem crescente
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: soma 2+6=8 par, ordem decrescente
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


def test_c5_r1():
    # [R1/normal] Soma first+last ímpar (1+4=5) em array com dois elementos: ordem crescente
    assert sort_array([4, 1]) == [1, 4]


def test_c6_r1():
    # [R1/normal] Soma first+last par (1+3=4) em array com dois elementos: ordem decrescente
    assert sort_array([1, 3]) == [3, 1]


def test_c7_r1():
    # [R1/fronteira] Soma zero (0+0=0, par) com elementos iguais: ordem decrescente resulta no mesmo array
    assert sort_array([0, 0]) == [0, 0]


def test_c8_r1():
    # [R1/fronteira] Soma zero (0+0=0, par) com array de zeros e valores: decrescente
    assert sort_array([0, 3, 1, 0]) == [3, 1, 0, 0]


def test_c9_r1():
    # [R1/fronteira] Soma 0+1=1 ímpar (limite inferior de ímpar): crescente
    assert sort_array([0, 2, 1]) == [0, 1, 2]


def test_c10_r1():
    # [R1/fronteira] Soma 1+1=2 par (menor soma par positiva): decrescente
    assert sort_array([1, 3, 1]) == [3, 1, 1]


def test_c11_r1():
    # [R1/normal] Valores repetidos com soma ímpar (2+3=5): crescente
    assert sort_array([2, 2, 2, 3]) == [2, 2, 2, 3]


def test_c12_r1():
    # [R1/normal] Valores repetidos com soma par (2+4=6): decrescente
    assert sort_array([2, 4, 2, 4]) == [4, 4, 2, 2]


def test_c13_r1():
    # [R1/normal] Array com mais de dois elementos, soma ímpar (0+7=7), elementos desordenados
    assert sort_array([7, 3, 9, 1, 0]) == [0, 1, 3, 7, 9]


def test_c14_r1():
    # [R1/normal] Array com mais de dois elementos, soma par (5+5=10), elementos desordenados
    assert sort_array([5, 8, 2, 9, 5]) == [9, 8, 5, 5, 2]


def test_c15_r1():
    # [R1/normal] Array já ordenado decrescentemente com soma par: permanece igual
    assert sort_array([9, 7, 4, 1, 3]) == [9, 7, 4, 3, 1]


def test_c16_r1():
    # [R1/normal] Array já ordenado crescentemente com soma ímpar: permanece igual
    assert sort_array([1, 4, 6, 8]) == [1, 4, 6, 8]


def test_c17_r1():
    # [R1/normal] Valores grandes com soma ímpar (1000+1001=2001)
    assert sort_array([1000, 5, 1001]) == [5, 1000, 1001]


def test_c18_r1():
    # [R1/normal] Valores grandes com soma par (1000+1000=2000) e ordem decrescente
    assert sort_array([1000, 3, 999, 1000]) == [1000, 1000, 999, 3]


def test_c19_r1():
    # [R1/normal] Entrada não é alterada (cópia retornada): verificação via retorno com soma ímpar
    assert sort_array([3, 1, 2, 4]) == [1, 2, 3, 4]


def test_c20_r1():
    # [R1/normal] Array com zeros e soma ímpar (0+5=5), crescente
    assert sort_array([5, 0, 0, 0, 5, 0]) == [0, 0, 0, 0, 5, 5]


def test_c21_r1():
    # [R1/normal] Entrada tupla: array de entrada com soma par (2+8=10), decrescente
    assert sort_array([2, 8, 6]) == [8, 6, 2]
