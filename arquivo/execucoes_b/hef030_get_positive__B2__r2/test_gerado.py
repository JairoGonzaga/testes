"""Testes gerados pela condição B2 (agente v2) para hef030_get_positive."""

import math

import pytest

from alvo import get_positive


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: mistura de negativos e positivos
    assert get_positive([-1, 2, -4, 5, 6]) == [2, 5, 6]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: contém zero e negativos, que devem ser removidos
    assert get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 9, 123, 1]


def test_c3_r1():
    # [R1/normal] Lista somente com positivos devolve todos, na mesma ordem
    assert get_positive([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_c4_r1():
    # [R1/normal] Lista somente com negativos devolve lista vazia
    assert get_positive([-1, -2, -3]) == []


def test_c5_r1():
    # [R1/normal] Lista vazia devolve lista vazia
    assert get_positive([]) == []


def test_c6_r1():
    # [R1/normal] Lista com um único positivo
    assert get_positive([7]) == [7]


def test_c7_r1():
    # [R1/normal] Lista com um único negativo devolve vazio
    assert get_positive([-7]) == []


def test_c8_r1():
    # [R1/normal] Preserva a ordem original dos positivos
    assert get_positive([9, 1, 5, 3]) == [9, 1, 5, 3]


def test_c9_r1():
    # [R1/normal] Preserva elementos repetidos entre positivos
    assert get_positive([2, 2, -2, 2]) == [2, 2, 2]


def test_c10_r1():
    # [R1/normal] Positivos decimais são mantidos
    assert get_positive([0.5, -0.5, 2.25, -3.0]) == [0.5, 2.25]


def test_c11_r1():
    # [R1/fronteira] Zero não é positivo e deve ser removido (lista só com zero)
    assert get_positive([0]) == []


def test_c12_r1():
    # [R1/fronteira] Zero no meio da lista é removido, demais positivos mantidos
    assert get_positive([0, 1, 0, 2, 0]) == [1, 2]


def test_c13_r1():
    # [R1/fronteira] Menor positivo inteiro (1) é incluído
    assert get_positive([-1, 1]) == [1]


def test_c14_r1():
    # [R1/fronteira] Menor valor negativo (-1) é excluído
    assert get_positive([-1, 0, 1]) == [1]


def test_c15_r1():
    # [R1/fronteira] Menor positivo decimal (0.0001) é incluído e -0.0001 excluído
    assert get_positive([-0.0001, 0.0001]) == [0.0001]


def test_c16_r1():
    # [R1/fronteira] Zero e -0.0 não são positivos e são removidos
    assert get_positive([0, -0.0, 0.0]) == []


def test_c17_r1():
    # [R1/fronteira] Inteiros grandes positivos são mantidos e negativos grandes removidos
    assert get_positive([10**30, -10**30]) == [10**30]


def test_c18_r1():
    # [R1/fronteira] Infinito positivo é positivo e é mantido; infinito negativo é removido
    assert get_positive([float('-inf'), float('inf')]) == [float('inf')]


def test_c19_r1():
    # [R1/normal] Lista com apenas um elemento positivo repetido várias vezes
    assert get_positive([3, 3, 3]) == [3, 3, 3]


def test_c20_r1():
    # [R1/normal] Alternância de sinais em lista longa
    assert get_positive([-5, 4, -3, 2, -1, 0, 1, 2, 3]) == [4, 2, 1, 2, 3]


def test_c21_r1():
    # [R1/normal] Positivos de grande magnitude mantidos e negativos removidos
    assert get_positive([-100, 100, -200, 200]) == [100, 200]
