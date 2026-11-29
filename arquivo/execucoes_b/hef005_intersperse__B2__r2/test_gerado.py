"""Testes gerados pela condição B2 (agente v2) para hef005_intersperse."""

import math

import pytest

from alvo import intersperse


def test_c1_r1():
    # [R1/normal] Lista vazia retorna lista vazia (exemplo da docstring)
    assert intersperse([], 4) == []


def test_c2_r1():
    # [R1/normal] Lista com três elementos intercala o delimitador entre cada par (exemplo da docstring)
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento não recebe delimitador, pois não há dois elementos consecutivos
    assert intersperse([7], 0) == [7]


def test_c4_r1():
    # [R1/fronteira] Lista com dois elementos recebe exatamente um delimitador entre eles
    assert intersperse([5, 6], 9) == [5, 9, 6]


def test_c5_r1():
    # [R1/normal] Lista com quatro elementos intercala três delimitadores
    assert intersperse([1, 2, 3, 4], 0) == [1, 0, 2, 0, 3, 0, 4]


def test_c6_r1():
    # [R1/normal] Lista com cinco elementos produz quatro delimitadores
    assert intersperse([10, 20, 30, 40, 50], -1) == [10, -1, 20, -1, 30, -1, 40, -1, 50]


def test_c7_r1():
    # [R1/normal] Delimitador negativo é inserido como qualquer outro inteiro
    assert intersperse([1, 2, 3], -5) == [1, -5, 2, -5, 3]


def test_c8_r1():
    # [R1/normal] Delimitador zero é tratado como valor comum
    assert intersperse([4, 8], 0) == [4, 0, 8]


def test_c9_r1():
    # [R1/normal] Elementos repetidos são preservados na ordem original
    assert intersperse([2, 2, 2], 3) == [2, 3, 2, 3, 2]


def test_c10_r1():
    # [R1/normal] Delimitador igual a um dos elementos da lista não altera a regra de inserção
    assert intersperse([1, 4, 1], 4) == [1, 4, 4, 4, 1]


def test_c11_r1():
    # [R1/normal] Elementos negativos e positivos misturados são intercalados corretamente
    assert intersperse([-1, 0, 1], 7) == [-1, 7, 0, 7, 1]


def test_c12_r1():
    # [R1/fronteira] Lista vazia com delimitador negativo ainda retorna lista vazia
    assert intersperse([], -3) == []


def test_c13_r1():
    # [R1/fronteira] Lista de um elemento com delimitador zero não insere nada
    assert intersperse([0], 0) == [0]


def test_c14_r1():
    # [R1/normal] Lista com seis elementos gera cinco delimitadores
    assert intersperse([1, 2, 3, 4, 5, 6], 8) == [1, 8, 2, 8, 3, 8, 4, 8, 5, 8, 6]


def test_c15_r1():
    # [R1/normal] Delimitador grande é inserido sem alteração de valor
    assert intersperse([1, 2], 1000000) == [1, 1000000, 2]


def test_c16_r1():
    # [R1/normal] Lista de elementos idênticos ao delimitador com comprimento três
    assert intersperse([9, 9, 9], 9) == [9, 9, 9, 9, 9]


def test_c17_r1():
    # [R1/normal] Ordem dos elementos de entrada é preservada na saída
    assert intersperse([30, 10, 20], 1) == [30, 1, 10, 1, 20]


def test_c18_r1():
    # [R1/normal] Lista com dois elementos negativos recebe o delimitador entre eles
    assert intersperse([-2, -3], 5) == [-2, 5, -3]


def test_c19_r1():
    # [R1/normal] Lista com sete elementos produz seis delimitadores em posições alternadas
    assert intersperse([1, 2, 3, 4, 5, 6, 7], 0) == [1, 0, 2, 0, 3, 0, 4, 0, 5, 0, 6, 0, 7]


def test_c20_r1():
    # [R1/normal] Entrada de lista de um elemento com delimitador positivo não recebe delimitador
    assert intersperse([42], 13) == [42]
