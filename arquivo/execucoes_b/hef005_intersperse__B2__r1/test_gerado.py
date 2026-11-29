"""Testes gerados pela condição B2 (agente v2) para hef005_intersperse."""

import math

import pytest

from alvo import intersperse


def test_c1_r1():
    # [R1/normal] Lista vazia retorna lista vazia (exemplo da docstring)
    assert intersperse([], 4) == []


def test_c2_r1():
    # [R1/normal] Lista com três elementos intercala o delimitador entre cada par consecutivo (exemplo da docstring)
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento não recebe delimitador, pois não há dois elementos consecutivos
    assert intersperse([7], 4) == [7]


def test_c4_r1():
    # [R1/fronteira] Lista com dois elementos recebe exatamente um delimitador entre eles
    assert intersperse([1, 2], 9) == [1, 9, 2]


def test_c5_r1():
    # [R1/normal] Lista com quatro elementos intercala três delimitadores
    assert intersperse([5, 6, 7, 8], 0) == [5, 0, 6, 0, 7, 0, 8]


def test_c6_r1():
    # [R1/normal] Delimitador negativo é inserido como qualquer outro inteiro
    assert intersperse([1, 2, 3], -1) == [1, -1, 2, -1, 3]


def test_c7_r1():
    # [R1/normal] Delimitador igual a zero é inserido corretamente
    assert intersperse([10, 20], 0) == [10, 0, 20]


def test_c8_r1():
    # [R1/normal] Elementos repetidos são preservados na ordem original e o delimitador é intercalado
    assert intersperse([2, 2, 2], 3) == [2, 3, 2, 3, 2]


def test_c9_r1():
    # [R1/normal] Delimitador igual a um elemento da lista não altera a regra de intercalação
    assert intersperse([1, 4, 3], 4) == [1, 4, 4, 4, 3]


def test_c10_r1():
    # [R1/normal] Lista com elementos negativos e positivos mantém a ordem e intercala o delimitador
    assert intersperse([-3, 0, 3], 100) == [-3, 100, 0, 100, 3]


def test_c11_r1():
    # [R1/normal] Lista com dois elementos iguais e delimitador diferente
    assert intersperse([0, 0], 1) == [0, 1, 0]


def test_c12_r1():
    # [R1/normal] Lista longa (dez elementos) gera nove delimitadores
    assert intersperse([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 0) == [1, 0, 2, 0, 3, 0, 4, 0, 5, 0, 6, 0, 7, 0, 8, 0, 9, 0, 10]


def test_c13_r1():
    # [R1/normal] Delimitador grande positivo é inserido sem alteração
    assert intersperse([1, 2], 1000000) == [1, 1000000, 2]


def test_c14_r1():
    # [R1/normal] Lista de dois elementos negativos com delimitador negativo
    assert intersperse([-1, -2], -5) == [-1, -5, -2]


def test_c15_r1():
    # [R1/normal] A lista original não é modificada e o resultado tem tamanho 2n-1 para n elementos
    assert intersperse([3, 1, 4, 1, 5], 9) == [3, 9, 1, 9, 4, 9, 1, 9, 5]


def test_c16_r1():
    # [R1/invalida] Entrada numbers que não é lista (inteiro) deve gerar erro de tipo
    with pytest.raises(TypeError):
        intersperse(5, 4)


def test_c17_r1():
    # [R1/invalida] Entrada delimeter que não é inteiro (string) deve gerar erro de tipo
    with pytest.raises(TypeError):
        intersperse([1, 2, 3], 'x')


def test_c18_r1():
    # [R1/fronteira] Lista com um único elemento negativo não recebe delimitador
    assert intersperse([-9], 2) == [-9]


def test_c19_r1():
    # [R1/normal] Lista com três elementos e delimitador zero intercala dois delimitadores
    assert intersperse([4, 8, 15], 0) == [4, 0, 8, 0, 15]


def test_c20_r1():
    # [R1/normal] Lista de dois elementos iguais a zero com delimitador negativo
    assert intersperse([0, 0, 0], -7) == [0, -7, 0, -7, 0]


def test_c21_r1():
    # [R1/invalida] Entrada numbers que é None deve gerar erro de tipo
    with pytest.raises(TypeError):
        intersperse(None, 4)
