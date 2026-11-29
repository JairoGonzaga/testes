"""Testes gerados pela condição B2 (agente v2) para hef005_intersperse."""

import math

import pytest

from alvo import intersperse


def test_c1_r1():
    # [R1/normal] Lista vazia retorna lista vazia (exemplo da docstring)
    assert intersperse([], 4) == []


def test_c2_r1():
    # [R1/normal] Três elementos com delimitador entre cada par consecutivo (exemplo da docstring)
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento não recebe delimitador
    assert intersperse([7], 4) == [7]


def test_c4_r1():
    # [R1/fronteira] Lista com dois elementos recebe exatamente um delimitador entre eles
    assert intersperse([1, 2], 4) == [1, 4, 2]


def test_c5_r1():
    # [R1/normal] Quatro elementos recebem delimitador entre cada par consecutivo
    assert intersperse([5, 6, 7, 8], 0) == [5, 0, 6, 0, 7, 0, 8]


def test_c6_r1():
    # [R1/normal] Delimitador negativo é inserido como qualquer outro inteiro
    assert intersperse([1, 2, 3], -1) == [1, -1, 2, -1, 3]


def test_c7_r1():
    # [R1/normal] Elementos negativos na lista são preservados e intercalados
    assert intersperse([-1, -2, -3], 9) == [-1, 9, -2, 9, -3]


def test_c8_r1():
    # [R1/normal] Elementos repetidos são preservados na ordem original
    assert intersperse([2, 2, 2], 3) == [2, 3, 2, 3, 2]


def test_c9_r1():
    # [R1/normal] Delimitador igual a um dos elementos da lista é inserido normalmente
    assert intersperse([1, 2, 1], 1) == [1, 1, 2, 1, 1]


def test_c10_r1():
    # [R1/normal] Delimitador zero é inserido corretamente
    assert intersperse([10, 20], 0) == [10, 0, 20]


def test_c11_r1():
    # [R1/normal] Lista com zero como elemento e delimitador diferente
    assert intersperse([0, 0], 5) == [0, 5, 0]


def test_c12_r1():
    # [R1/normal] Lista de muitos elementos gera 2n-1 saídas com delimitador nas posições ímpares
    assert intersperse([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 100) == [1, 100, 2, 100, 3, 100, 4, 100, 5, 100, 6, 100, 7, 100, 8, 100, 9, 100, 10]


def test_c13_r1():
    # [R1/normal] Delimitador grande é inserido sem alteração de valor
    assert intersperse([1, 2], 1000000) == [1, 1000000, 2]


def test_c14_r1():
    # [R1/normal] Lista com elementos mistos de sinal e delimitador positivo
    assert intersperse([-5, 0, 5], 3) == [-5, 3, 0, 3, 5]


def test_c15_r1():
    # [R1/normal] Lista de dois elementos iguais ao delimitador
    assert intersperse([4, 4], 4) == [4, 4, 4]


def test_c16_r1():
    # [R1/normal] Entrada numbers passada como argumento nomeado
    assert intersperse(numbers=[1, 2, 3], delimeter=4) == [1, 4, 2, 4, 3]


def test_c17_r1():
    # [R1/normal] Lista vazia com delimitador negativo retorna lista vazia
    assert intersperse([], -9) == []


def test_c18_r1():
    # [R1/fronteira] Lista com um único elemento negativo não recebe delimitador
    assert intersperse([-3], 8) == [-3]


def test_c19_r1():
    # [R1/normal] Números grandes preservados e intercalados
    assert intersperse([10000, 20000, 30000], 1) == [10000, 1, 20000, 1, 30000]


def test_c20_r1():
    # [R1/normal] Delimitador não altera a lista de entrada original (comportamento de retorno novo)
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]
