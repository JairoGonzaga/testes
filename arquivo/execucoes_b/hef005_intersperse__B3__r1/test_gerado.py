"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef005_intersperse."""

import math

import pytest

from alvo import intersperse


def test_c1_r1():
    # [R1/normal] Lista vazia retorna lista vazia (sem delimitadores a inserir)
    r = intersperse([], 4)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: três elementos com delimitador 4
    r = intersperse([1, 2, 3], 4)
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 2, 4, 3]


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento: nenhum delimitador deve ser inserido
    r = intersperse([7], 4)
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c4_r1():
    # [R1/fronteira] Lista com dois elementos: exatamente um delimitador entre eles
    r = intersperse([1, 2], 9)
    assert type(r).__name__ == 'list'
    assert r == [1, 9, 2]


def test_c5_r1():
    # [R1/normal] Lista com quatro elementos: três delimitadores intercalados
    r = intersperse([1, 2, 3, 4], 0)
    assert type(r).__name__ == 'list'
    assert r == [1, 0, 2, 0, 3, 0, 4]


def test_c6_r1():
    # [R1/normal] Delimitador negativo é inserido como qualquer outro inteiro
    r = intersperse([5, 6, 7], -1)
    assert type(r).__name__ == 'list'
    assert r == [5, -1, 6, -1, 7]


def test_c7_r1():
    # [R1/normal] Elementos negativos na lista são preservados
    r = intersperse([-1, -2, -3], 8)
    assert type(r).__name__ == 'list'
    assert r == [-1, 8, -2, 8, -3]


def test_c8_r1():
    # [R1/normal] Elementos repetidos na lista são preservados na ordem
    r = intersperse([2, 2, 2], 3)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 2, 3, 2]


def test_c9_r1():
    # [R1/normal] Delimitador igual a um dos elementos da lista não altera a regra de intercalação
    r = intersperse([1, 4, 2], 4)
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 4, 4, 2]


def test_c10_r1():
    # [R1/normal] Delimitador zero entre elementos
    r = intersperse([1, 2], 0)
    assert type(r).__name__ == 'list'
    assert r == [1, 0, 2]


def test_c11_r1():
    # [R1/normal] Lista com elemento zero
    r = intersperse([0, 1, 0], 5)
    assert type(r).__name__ == 'list'
    assert r == [0, 5, 1, 5, 0]


def test_c12_r1():
    # [R1/fronteira] Lista de cinco elementos, verificando a quantidade de delimitadores (n-1)
    r = intersperse([1, 2, 3, 4, 5], 6)
    assert type(r).__name__ == 'list'
    assert r == [1, 6, 2, 6, 3, 6, 4, 6, 5]


def test_c13_r1():
    # [R1/normal] Parâmetros passados por nome (kwargs) produzem o mesmo resultado
    r = intersperse(numbers=[1, 2, 3], delimeter=4)
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 2, 4, 3]


def test_c14_r1():
    # [R1/normal] Lista longa de elementos pequenos mantém a ordem e o padrão de intercalação
    r = intersperse([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 0)
    assert type(r).__name__ == 'list'
    assert r == [1, 0, 2, 0, 3, 0, 4, 0, 5, 0, 6, 0, 7, 0, 8, 0, 9, 0, 10]


def test_c15_r1():
    # [R1/normal] Delimitador grande positivo
    r = intersperse([1, 2], 1000)
    assert type(r).__name__ == 'list'
    assert r == [1, 1000, 2]


def test_c16_r1():
    # [R1/normal] Lista de elementos idênticos ao delimitador
    r = intersperse([4, 4, 4], 4)
    assert type(r).__name__ == 'list'
    assert r == [4, 4, 4, 4, 4]


def test_c17_r1():
    # [R1/fronteira] Lista de dois elementos negativos com delimitador positivo
    r = intersperse([-5, -6], 2)
    assert type(r).__name__ == 'list'
    assert r == [-5, 2, -6]


def test_c18_r1():
    # [R1/normal] Ordem dos elementos da entrada não é alterada, apenas intercalada
    r = intersperse([9, 1, 5], 3)
    assert type(r).__name__ == 'list'
    assert r == [9, 3, 1, 3, 5]


def test_c19_r1():
    # [R1/normal] Lista com dois elementos e delimitador negativo
    r = intersperse([10, 20], -3)
    assert type(r).__name__ == 'list'
    assert r == [10, -3, 20]


def test_c20_r1():
    # [R1/normal] Lista de três zeros com delimitador 1
    r = intersperse([0, 0, 0], 1)
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 0, 1, 0]
