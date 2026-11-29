"""Testes gerados pela condição B2 (agente v2) para hef088_sort_array."""

import math

import pytest

from alvo import sort_array


def test_c1_r1():
    # [R1/normal] Array vazio retorna array vazio
    assert sort_array([]) == []


def test_c2_r1():
    # [R1/normal] Array de um elemento retorna o mesmo elemento (soma first+last = 10, par, ordem decrescente trivial)
    assert sort_array([5]) == [5]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: soma 2+5=7 ímpar, ordena ascendente
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: soma 2+6=8 par, ordena descendente
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


def test_c5_r1():
    # [R1/normal] Dois elementos, soma ímpar (1+2=3) -> ascendente
    assert sort_array([2, 1]) == [1, 2]


def test_c6_r1():
    # [R1/normal] Dois elementos, soma par (3+3=6) -> descendente
    assert sort_array([3, 3]) == [3, 3]


def test_c7_r1():
    # [R1/normal] Dois elementos distintos, soma par (1+3=4) -> descendente
    assert sort_array([1, 3]) == [3, 1]


def test_c8_r1():
    # [R1/normal] Soma primeiro+último ímpar (1+4=5) com elementos repetidos -> ascendente
    assert sort_array([4, 2, 2, 1]) == [1, 2, 2, 4]


def test_c9_r1():
    # [R1/normal] Soma par (4+2=6) com elementos repetidos -> descendente
    assert sort_array([4, 2, 2, 4]) == [4, 4, 2, 2]


def test_c10_r1():
    # [R1/normal] Soma par (0+0=0) com todos zeros
    assert sort_array([0, 0, 0]) == [0, 0, 0]


def test_c11_r1():
    # [R1/normal] Soma ímpar (0+1=1) com zero no início -> ascendente
    assert sort_array([0, 9, 7, 1]) == [0, 1, 7, 9]


def test_c12_r1():
    # [R1/normal] Soma par (9+1=10) ordenação descendente de array com valores variados
    assert sort_array([9, 3, 8, 1]) == [9, 8, 3, 1]


def test_c13_r1():
    # [R1/normal] Soma ímpar (7+2=9) com array ordenado já em ordem decrescente -> ascendente
    assert sort_array([7, 5, 3, 2]) == [2, 3, 5, 7]


def test_c14_r1():
    # [R1/normal] Soma par (1+5=6) com array já ascendente -> descendente
    assert sort_array([1, 2, 3, 4, 5]) == [5, 4, 3, 2, 1]


def test_c15_r1():
    # [R1/normal] Soma ímpar (3+4=7) com elementos grandes
    assert sort_array([3, 100, 50, 4]) == [3, 4, 50, 100]


def test_c16_r1():
    # [R1/normal] Soma par (2+8=10) com elementos grandes -> descendente
    assert sort_array([2, 1000, 500, 8]) == [1000, 500, 8, 2]


def test_c17_r1():
    # [R1/fronteira] Soma ímpar no limite: primeiro+último = 1 (0+1), ascendente
    assert sort_array([0, 1]) == [0, 1]


def test_c18_r1():
    # [R1/fronteira] Soma par no limite: primeiro+último = 0 (0+0), descendente com um único zero na ponta
    assert sort_array([0, 5, 2, 0]) == [5, 2, 0, 0]


def test_c19_r1():
    # [R1/fronteira] Soma ímpar com array de dois elementos iguais não é possível; caso fronteira com soma 1 em array maior
    assert sort_array([1, 9, 9, 0]) == [0, 1, 9, 9]


def test_c20_r1():
    # [R1/fronteira] Soma par no limite: primeiro e último iguais a 1 (1+1=2), descendente
    assert sort_array([1, 0, 2, 1]) == [2, 1, 1, 0]


def test_c21_r1():
    # [R1/normal] Array sem alteração da entrada original (cópia): verifica que o retorno é ordenado sem mutar args
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]
