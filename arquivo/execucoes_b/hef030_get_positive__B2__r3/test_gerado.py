"""Testes gerados pela condição B2 (agente v2) para hef030_get_positive."""

import math

import pytest

from alvo import get_positive


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: mistura de negativos e positivos
    assert get_positive([-1, 2, -4, 5, 6]) == [2, 5, 6]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: zero é removido, positivos repetidos são mantidos na ordem
    assert get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 9, 123, 1]


def test_c3_r1():
    # [R1/normal] Lista somente com positivos é devolvida inteira e na mesma ordem
    assert get_positive([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_c4_r1():
    # [R1/normal] Lista somente com negativos resulta em lista vazia
    assert get_positive([-1, -2, -3]) == []


def test_c5_r1():
    # [R1/normal] Lista vazia resulta em lista vazia
    assert get_positive([]) == []


def test_c6_r1():
    # [R1/fronteira] Zero isolado não é positivo e não deve ser incluído
    assert get_positive([0]) == []


def test_c7_r1():
    # [R1/fronteira] Menor número positivo inteiro (1) é incluído
    assert get_positive([1]) == [1]


def test_c8_r1():
    # [R1/fronteira] -1 (imediatamente abaixo de zero) é excluído
    assert get_positive([-1]) == []


def test_c9_r1():
    # [R1/fronteira] Zeros entre positivos e negativos são todos removidos, positivos mantidos
    assert get_positive([0, 0, 4, 0, -4, 0]) == [4]


def test_c10_r1():
    # [R1/normal] Positivos repetidos são todos mantidos
    assert get_positive([7, 7, 7]) == [7, 7, 7]


def test_c11_r1():
    # [R1/normal] Ordem original é preservada (não ordenar)
    assert get_positive([9, 1, 5, 3]) == [9, 1, 5, 3]


def test_c12_r1():
    # [R1/normal] Negativo como primeiro e último elemento é removido, positivos do meio mantidos
    assert get_positive([-5, 2, 3, -6]) == [2, 3]


def test_c13_r1():
    # [R1/normal] Positivo como único elemento depois de vários negativos
    assert get_positive([-3, -2, -1, 10]) == [10]


def test_c14_r1():
    # [R1/normal] Lista alternando positivo e negativo
    assert get_positive([1, -1, 2, -2, 3, -3]) == [1, 2, 3]


def test_c15_r1():
    # [R1/normal] Lista de tamanho 1 com negativo
    assert get_positive([-100]) == []


def test_c16_r1():
    # [R1/normal] Valores grandes positivos são mantidos
    assert get_positive([10, 1000000, 999999999]) == [10, 1000000, 999999999]


def test_c17_r1():
    # [R1/normal] Números decimais positivos são incluídos e decimais negativos excluídos
    assert get_positive([0.5, -0.5, 2.25, -3.75]) == [0.5, 2.25]


def test_c18_r1():
    # [R1/fronteira] Número positivo muito pequeno (0.0001) é considerado positivo
    assert get_positive([0.0001, -0.0001]) == [0.0001]


def test_c19_r1():
    # [R1/normal] Infinito positivo é considerado positivo
    assert get_positive([float('inf'), -1]) == [float('inf')]


def test_c20_r1():
    # [R1/normal] Infinito negativo é excluído
    assert get_positive([float('-inf'), 2]) == [2]


def test_c21_r1():
    # [R1/normal] Inteiro muito grande positivo é mantido e negativo grande excluído
    assert get_positive([10**30, -10**30]) == [10**30]


def test_c22_r1():
    # [R1/normal] Lista de tamanho grande com padrão misto mantém apenas positivos na ordem
    assert get_positive([1, -1, 2, -2, 3, -3, 4, -4, 5, 0]) == [1, 2, 3, 4, 5]
